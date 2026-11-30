"""Strategy-coordinated software testing agent."""

import base64
import re
import json
import shlex
from pathlib import Path

import yaml
from minisweagent.agents.default import DefaultAgent, LimitsExceeded

from student.strategies.static_analysis import analyze_source
from student.strategies.selector import build_test_plan
from student.strategies.generation import generate_candidate_tests
from student.strategies.validation import validate_test_source


MAX_SUBMITTED_TESTS = 300
MAX_AGENT_STEPS = 120
MAX_SHELL_COMMAND_TIMEOUT_SECONDS = 120
PER_TEST_TIMEOUT_SECONDS = 10
MAX_TEST_SUITE_TIMEOUT_SECONDS = 300
TEST_SUITE_TIMEOUT_SECONDS = 110
MAX_PROJECT_TOKENS = 400_000

# Mutation analysis: calls of `mutants` (about 85 s each) until all mutants are judged.
MUTANTS_MAX_CALLS = 10   # slow machines need more calls to judge every mutant

# Failing-test check: at most this many failing tests are reviewed by the model,
# each in its own short conversation, while at least VERIFY_MIN_TOKENS are left.
VERIFY_MAX_TESTS = 12
VERIFY_MIN_TOKENS = 7_000
VERIFY_MAX_COMPLETION = 3_000

# Focused loop (v4): instead of one long conversation, one short fresh conversation
# per function, chosen by mutation analysis. False restores the original agent loop.
USE_FOCUSED_LOOP = True
FOCUS_MAX_TARGETS = 60
FOCUS_MIN_TOKENS = 12_000        # stop starting new functions below this
FOCUS_MAX_COMPLETION = 4_000
FOCUS_VERIFY_PER_FILE = 0   # model review of failing tests; the repair check replaces it
# Repair check (repaircheck.py): a failing new test is kept only if one small change on a
# line the existing tests do not check makes it pass. Others are dropped as false alarms.
USE_REPAIR_CHECK = True
REPAIR_MAX_CALLS = 40   # each call stops at its own 60 s deadline (well under the 120 s limit)
# Ablation for the report: False = same loop, but functions are taken in source order
# and the prompt gets no mutation-analysis lines (shows what the mutation guidance adds).
FOCUS_USE_MUTANTS = True
# Coverage-guided second pass: if the first tests never execute some of the function's
# unchecked lines, ask once more for tests that reach them (naming the branch conditions).
FOCUS_REACH_PASS = True
# Second tries: once every function has its first tests, spend the remaining budget on a
# second, different set of tests per function (runs find different bugs; keep all valid tests).
FOCUS_SECOND_TRIES = True
# Branch targets: a function whose unchecked lines sit in several inner functions (a decorator
# building a different wrapper per option) is split into one target per inner function.
FOCUS_SPLIT_BRANCHES = True
SPLIT_MAX_PARTS = 4
VERDICT_LOG = []
CRASH_ERRORS = {
    "TypeError", "AttributeError", "NameError", "UnboundLocalError", "ImportError",
    "ModuleNotFoundError", "SyntaxError", "IndentationError", "RecursionError",
    "FixtureLookupError", "PostcheckTimeout", "SetupError",
}
TOKEN_BUDGET_RESERVE = 70_000  # leaves room for _verify_failing_tests
MAX_TEST_OUTPUT_CHARS = 20000


def _module_name_for_file(filename, package):
    """Convert a package-relative Python file path into an import path."""
    package_path = Path(package.replace(".", "/"))
    file_path = Path(filename)

    try:
        relative_path = file_path.relative_to(package_path)
    except ValueError:
        return None

    module_parts = list(package.replace("/", ".").split("."))
    relative_parts = list(relative_path.with_suffix("").parts)

    if relative_parts == ["__init__"]:
        relative_parts = []

    if not relative_parts or relative_parts[-1] != "__init__":
        module_parts.extend(
            part for part in relative_parts if part != "__init__"
        )

    module = ".".join(module_parts)

    if not module or any(
        not part.isidentifier() for part in module.split(".")
    ):
        return None

    return module

def _run_mutation_analysis(env, package):
    """Run mutation analysis in the project workspace. Fail safely."""
    tool_path = Path(__file__).resolve().parent / "tools" / "mutants"

    command = (
        f"python {shlex.quote(str(tool_path))} "
        f"--target {shlex.quote(package)} "
        "--time 80 --top 12 --json"
    )

    try:
        # Results are cached between calls, so each call judges more mutants.
        for _ in range(MUTANTS_MAX_CALLS):
            result = env.execute({"command": command})
            output = result.get("output", "")
            try:
                progress = json.loads(output)
            except ValueError:
                break
            left = progress.get("left")
            if left is None:
                left = progress.get("mutants", 0) - progress.get("tested", 0)
            if left <= 0:
                break

        if not output:
            print("Mutation analysis returned no output; skipping.")
            return {}

        data = json.loads(output)

        if not isinstance(data, dict) or not isinstance(data.get("functions"), list):
            print("Mutation analysis returned an unexpected format; skipping.")
            return {}

        print(
            "Mutation analysis: "
            f"{data.get('survived', 0)} surviving candidates, "
            f"{data.get('killed', 0)} killed."
        )
        return data

    except Exception as exc:
        print(f"Mutation analysis unavailable; continuing without it: {exc}")
        return {}

def _get_project_analysis(env, package):
    """Analyze the project using static analysis and Person B's tools."""
    package_path = shlex.quote(package)
    tool_directory = Path(__file__).resolve().parent / "tools"

    def run_analysis_tool(tool_name, fallback):
        """Run a bundled analysis tool without breaking static analysis."""
        tool_path = tool_directory / tool_name

        command = (
            f"python {shlex.quote(str(tool_path))} "
            f"{package_path}"
        )

        try:
            result = env.execute({"command": command})
            output = result.get("output", "")

            if not output.strip():
                raise RuntimeError("Tool returned no output")

            data = json.loads(output)

            if not isinstance(data, dict):
                raise RuntimeError("Tool returned an unexpected JSON format")

            return data

        except Exception as error:
            print(f"{tool_name} warning: {error}")
            return fallback

    specifications = run_analysis_tool(
        "spec_extract",
        {"files": [], "warnings": []},
    )

    boundary_analysis = run_analysis_tool(
        "boundary_analysis",
        {"results": [], "warnings": []},
    )

    metamorphic_analysis = run_analysis_tool(
        "metamorphic_testing",
        {"results": [], "warnings": []},
    )

    mutation_data = _run_mutation_analysis(env, package)

    result = env.execute({
        "command": (
            f"find {package_path} -type f -name '*.py' "
            "-not -path '*/__pycache__/*' "
            "-not -path '*/tests/*' "
            "-not -path '*/test_*' "
            "| head -40"
        )
    })

    filenames = [
        line.strip()
        for line in result.get("output", "").splitlines()
        if line.strip().endswith(".py")
    ]

    analyses = []

    for filename in filenames:
        module = _module_name_for_file(filename, package)

        if module is None:
            continue

        read_result = env.execute({
            "command": "cat " + shlex.quote(filename)
        })

        source = read_result.get("output", "")

        if not source:
            continue

        analysis = analyze_source(source)

        if analysis.get("valid_python"):
            for function in analysis["functions"]:
                function["file"] = filename
                function["module"] = module

            analyses.extend(analysis["functions"])

    # Match extracted documentation to functions and methods.
    documented = {}

    for file_data in specifications.get("files", []):
        file_path = file_data.get("path")

        for definition in file_data.get("definitions", []):
            name = definition.get("name")

            if name:
                documented.setdefault(
                    (file_path, name), []
                ).append(definition)

            for method in definition.get("methods", []):
                method_name = method.get("name")

                if method_name:
                    documented.setdefault(
                        (file_path, method_name), []
                    ).append({
                        **method,
                        "class": definition.get("name"),
                    })

    # Match boundary suggestions to their source files.
    boundaries_by_file = {}

    for file_data in boundary_analysis.get("results", []):
        file_path = file_data.get("file")

        if file_path:
            boundaries_by_file.setdefault(file_path, []).extend(
                file_data.get("boundaries", [])
            )

    # Person B's metamorphic tool returns individual relationship records.
    relations_by_operation = {}

    for relation in metamorphic_analysis.get("results", []):
        if not isinstance(relation, dict):
            continue

        file_path = relation.get("file")
        operations = relation.get("operations", [])

        for operation in operations:
            relations_by_operation.setdefault(
                (file_path, operation), []
            ).append(relation)

    # Attach available evidence to each analyzed function.
    for function in analyses:
        filename = function.get("file")
        name = function.get("function")

        function["specification_evidence"] = documented.get(
            (filename, name), []
        )

        # Match source comparisons to the function's line range.
        start_line = function.get("line", 0)

        later_lines = [
            other.get("line", 0)
            for other in analyses
            if other.get("file") == filename
            and other.get("line", 0) > start_line
        ]

        end_line = min(later_lines) if later_lines else float("inf")

        function["source_boundary_candidates"] = [
            boundary
            for boundary in boundaries_by_file.get(filename, [])
            if start_line <= boundary.get("line", 0) < end_line
        ]

        function["metamorphic_suggestions"] = (
            relations_by_operation.get((filename, name), [])
        )

        mutation_survivors = []

        for mutation_function in mutation_data.get("functions", []):
            mutation_file = Path(
                mutation_function.get("file", "")
            ).as_posix()

            mutation_name = mutation_function.get("function", "")

            same_file = (
                filename == mutation_file
                or filename.endswith("/" + mutation_file)
                or mutation_file.endswith("/" + filename)
            )

            same_function = (
                mutation_name == name
                or mutation_name.endswith("." + name)
            )

            if same_file and same_function:
                mutation_survivors.extend(
                    mutation_function.get("survived", [])
                )

        function["mutation_survivors"] = mutation_survivors

    plan = build_test_plan({"valid_python": True, "functions": analyses})

    # Preserve mutation findings when the strategy planner builds its plan.
    for item in plan:
        for function in analyses:
            if (
                item.get("function") == function.get("function")
                and item.get("file") == function.get("file")
            ):
                item["mutation_survivors"] = function.get(
                    "mutation_survivors", []
                )
                break

    return plan


def _write_candidate_tests(env, candidates, output_dir):
    """Validate and write candidate tests without overwriting files."""
    written = []
    seen_filenames = set()

    for candidate in candidates:
        if not isinstance(candidate, dict):
            continue

        filename = candidate.get("filename")
        content = candidate.get("source")
        technique = candidate.get("technique", "unknown")

        if not isinstance(filename, str) or not isinstance(content, str):
            print("Rejected candidate with invalid filename or source.")
            continue

        if (
            not filename.startswith("test_agent_")
            or not filename.endswith(".py")
            or "/" in filename
            or "\\" in filename
        ):
            print(f"Rejected candidate with unsafe filename: {filename}")
            continue

        if filename in seen_filenames:
            continue

        seen_filenames.add(filename)

        valid, problems = validate_test_source(content)

        if not valid:
            print(
                f"Rejected candidate {filename}: "
                + "; ".join(problems)
            )
            continue

        encoded = base64.b64encode(
            content.encode("utf-8")
        ).decode("ascii")

        remote_code = (
            "import base64; "
            "from pathlib import Path; "
            "import sys; "
            "directory = Path(sys.argv[1]); "
            "filename = sys.argv[2]; "
            "content = base64.b64decode(sys.argv[3]).decode('utf-8'); "
            "directory.mkdir(parents=True, exist_ok=True); "
            "target = directory / filename; "
            "status = ('conflict' if target.is_symlink() else "
            "('same' if target.exists() and "
            "target.read_text(encoding='utf-8') == content else "
            "('conflict' if target.exists() else 'created'))); "
            "target.write_text(content, encoding='utf-8') "
            "if status == 'created' else None; "
            "print(status)"
        )

        command = (
            "python -c "
            + shlex.quote(remote_code)
            + " "
            + shlex.quote(str(output_dir))
            + " "
            + shlex.quote(filename)
            + " "
            + shlex.quote(encoded)
        )

        result = env.execute(
            _apply_shell_timeout({"command": command})
        )

        lines = result.get("output", "").strip().splitlines()
        status = lines[-1] if lines else ""

        if status in {"created", "same"}:
            written.append({
                "filename": filename,
                "technique": technique,
            })
            print(f"Accepted candidate file: {filename}")
        else:
            print(
                f"Rejected conflicting or unwritable candidate: {filename}"
            )

    return written


def _run_generated_tests(env, output_dir):
    """Run generated tests with pytest-timeout or a built-in fallback."""

    fallback_script = r'''
import signal
import sys
import threading
import pytest

class BuiltInPerTestTimeout:
    @pytest.hookimpl(hookwrapper=True)
    def pytest_runtest_protocol(self, item, nextitem):
        if (
            not hasattr(signal, "SIGALRM")
            or threading.current_thread() is not threading.main_thread()
        ):
            yield
            return

        old_handler = signal.getsignal(signal.SIGALRM)
        old_timer = signal.getitimer(signal.ITIMER_REAL)

        def timeout_handler(signum, frame):
            print("__PER_TEST_TIMEOUT__", flush=True)
            raise TimeoutError(
                "Test exceeded the 10-second per-test timeout"
            )

        signal.signal(signal.SIGALRM, timeout_handler)
        signal.setitimer(signal.ITIMER_REAL, 10)

        try:
            yield
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
            signal.signal(signal.SIGALRM, old_handler)

            if old_timer[0] > 0:
                signal.setitimer(
                    signal.ITIMER_REAL,
                    old_timer[0],
                    old_timer[1],
                )

test_dir = sys.argv[1]

exit_code = pytest.main(
    [
        "-q",
        "--tb=short",
        "--disable-warnings",
        test_dir,
    ],
    plugins=[BuiltInPerTestTimeout()],
)

sys.exit(int(exit_code))
'''

    runner = r'''
import subprocess
import sys

test_dir = sys.argv[1]

try:
    help_result = subprocess.run(
        [sys.executable, "-m", "pytest", "--help"],
        capture_output=True,
        text=True,
        timeout=15,
    )

    help_text = (
        (help_result.stdout or "") +
        (help_result.stderr or "")
    )

    has_timeout_plugin = "--timeout" in help_text

    if has_timeout_plugin:
        print("__PER_TEST_TIMEOUT_PLUGIN__", flush=True)
        command = [
            sys.executable, "-m", "pytest",
            "-q", "--tb=short", "--disable-warnings",
            "--timeout=10", test_dir,
        ]
    else:
        print("__BUILT_IN_TIMEOUT_FALLBACK__", flush=True)
        fallback = sys.argv[2]
        command = [
            sys.executable, "-c", fallback, test_dir
        ]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        timeout=110,
    )

    if result.stdout:
        print(result.stdout, end="")

    if result.stderr:
        print(result.stderr, end="", file=sys.stderr)

    sys.exit(result.returncode)

except subprocess.TimeoutExpired as exc:
    print("__SUITE_TIMEOUT__", flush=True)

    for output in (exc.stdout, exc.stderr):
        if output:
            if isinstance(output, bytes):
                output = output.decode("utf-8", errors="replace")
            print(output)

    sys.exit(124)
'''

    encoded_runner = base64.b64encode(
        runner.encode("utf-8")
    ).decode("ascii")

    encoded_fallback = base64.b64encode(
        fallback_script.encode("utf-8")
    ).decode("ascii")

    command = (
        "python -c "
        + shlex.quote(
            "import base64; exec(base64.b64decode("
            + repr(encoded_runner)
            + ").decode('utf-8'))"
        )
        + " "
        + shlex.quote(str(output_dir))
        + " "
        + shlex.quote(
            base64.b64decode(encoded_fallback).decode("utf-8")
        )
    )

    print("Running generated tests for initial execution and triage...")
    result = env.execute({"command": command})

    if isinstance(result, dict):
        output = str(result.get("output", ""))
        exit_code = result.get(
            "returncode",
            result.get("exit_code"),
        )
    else:
        output = str(result)
        exit_code = None

    output = output[-MAX_TEST_OUTPUT_CHARS:]

    if (
        "__SUITE_TIMEOUT__" in output
        or "__PER_TEST_TIMEOUT__" in output
        or "Timeout (>" in output
        or exit_code == 124
    ):
        status = "timeout_or_inconclusive"
    elif exit_code == 0:
        status = "passed"
    elif exit_code is not None:
        status = "failures_or_collection_errors"
    elif any(
        marker in output
        for marker in (
            " failed",
            " error",
            "ERROR",
            " interrupted",
            "No tests ran",
        )
    ):
        status = "failures_or_collection_errors"
    else:
        status = "completed_with_unknown_exit_status"

    if "__PER_TEST_TIMEOUT_PLUGIN__" in output:
        timeout_method = "pytest-timeout plugin"
    elif "__BUILT_IN_TIMEOUT_FALLBACK__" in output:
        timeout_method = "built-in signal fallback"
    else:
        timeout_method = "not confirmed"

    return {
        "status": status,
        "output": output,
        "exit_code": exit_code,
        "per_test_timeout": "10 seconds (" + timeout_method + ")",
    }


def _execution_instructions(execution_result):
    """Convert the initial pytest result into agent instructions."""
    if not execution_result:
        return [
            "No coordinator-managed pytest run was available.",
            "Run the generated tests before drawing conclusions.",
        ]

    status = execution_result.get("status", "unknown")
    output = execution_result.get("output", "")
    exit_code = execution_result.get("exit_code")

    instructions = [
        "\nCOORDINATOR-MANAGED INITIAL TEST EXECUTION:",
        f"Initial pytest status: {status}",
        f"Initial pytest exit code: {exit_code}",
        "The coordinator has already attempted one initial run.",
        "Inspect the captured output before deciding what to do.",
        "Do not rerun unchanged tests merely to repeat the same result.",
    ]

    if status == "passed":
        instructions.append(
            "The initial generated suite passed. Preserve valid tests. "
            "You may add further documentation-grounded tests."
        )

    elif status == "timeout_or_inconclusive":
        instructions.append(
            "The initial run timed out or was inconclusive. Do not classify "
            "this as a product bug."
        )

    elif status == "execution_error":
        instructions.append(
            "The coordinator could not complete the initial pytest command. "
            "Treat this as an execution or infrastructure problem."
        )

    elif status == "failures_or_collection_errors":
        instructions.append(
            "Inspect failures and tracebacks. Identify whether they are "
            "caused by syntax, imports, dependencies, invalid arguments, "
            "setup, or a possible product assertion failure."
        )

    instructions.extend([
        "For each failing test, inspect the relevant traceback.",
        "Check public documentation, docstrings, signatures, and "
        "preconditions before retaining a test.",
        "Import errors, collection errors, syntax errors, missing "
        "dependencies, and invalid setup are not confirmed bugs.",
        "A reproducible assertion failure on a documented valid input "
        "may be a potential bug-finding test.",
        "Inspect Hypothesis counterexamples and confirm valid preconditions.",
        "Remove or correct tests whose assumptions or inputs are invalid.",
        "Do not weaken a valid assertion to make it pass.",
        "Avoid repeating unchanged tests.",
        "\nINITIAL PYTEST OUTPUT:",
        output or "(No pytest output was captured.)",
    ])

    return instructions


def _strategy_instructions(
    plan,
    generated_candidates=None,
    execution_result=None,
):
    """Turn selected workflows and execution results into instructions."""
    instructions = [
        "Use the following strategy plan to guide test generation.",
        "Only use techniques explicitly selected for each function.",
        "Do not invent undocumented input limits or expected outputs.",
        "Check function signatures and public APIs before choosing inputs.",
        "All generated tests must go in tests_new/.",
        "",
        "TEST EXECUTION AND FAILURE TRIAGE:",
        "Inspect complete relevant pytest output and tracebacks.",
        "Do not automatically classify every failing Hypothesis test as "
        "a product bug.",
        "Confirm minimized counterexamples satisfy documented preconditions.",
        "TypeErrors caused by incompatible generated arguments are "
        "test-generation problems, not product bugs.",
        "Import errors, collection errors, syntax errors, and missing "
        "dependencies are infrastructure or generation problems.",
        "Timeouts and flaky results must not be reported as confirmed bugs.",
        "Never weaken a valid assertion merely to make a test pass.",
        "Do not report a bug solely because a test failed.",
    ]

    for item in plan:
        function = item["function"]

        instructions.append(f"\nFunction: {function}")
        instructions.append(
            f"Risk: {item['risk']['level']} "
            f"({item['risk']['score']}/10)"
        )

        for specification in item.get("specification_evidence", []):
            instructions.append(
                "SPECIFICATION EVIDENCE: "
                f"{specification.get('docstring') or 'No docstring'}; "
                f"parameters={specification.get('parameters', [])}; "
                f"returns={specification.get('returns')}"
            )

        for boundary in item.get("source_boundary_candidates", []):
            instructions.append(
                "SOURCE BOUNDARY SUGGESTION (verify against documentation): "
                f"{boundary.get('expression')} "
                f"{boundary.get('operator')} "
                f"{boundary.get('boundary')}; "
                f"candidate values={boundary.get('candidates')}"
            )

        for relation in item.get("metamorphic_suggestions", []):
            instructions.append(
                "METAMORPHIC SUGGESTION (requires specification validation): "
                f"{relation.get('relationship')}; "
                f"operations={relation.get('operations')}; "
                f"{relation.get('description')}"
            )

        for survivor in item.get("mutation_survivors", [])[:5]:
            instructions.append(
                "MUTATION TESTING GUIDANCE (not proof of a bug): "
                f"Line {survivor.get('line')}: "
                f"{survivor.get('change', 'unknown change')}; "
                f"status={survivor.get('status', 'unknown')}; "
                f"code={survivor.get('code', '')}. "
                "Check documented behavior before writing a test."
            )

        workflows = item.get("generation_workflows", [])

        if not workflows:
            instructions.append(
                "No specialized generation workflow was selected. "
                "Use ordinary documentation-grounded example tests."
            )
            continue

        for workflow in workflows:
            technique = workflow["technique"]

            if technique == "boundary_value":
                instructions.append(
                    "BOUNDARY VALUE ANALYSIS: Use only documented numeric "
                    "boundaries. Respect inclusivity and documented steps. "
                    "Assert rejection only when documented exception "
                    "behaviour is available."
                )

            elif technique == "equivalence_partitioning":
                instructions.append(
                    "EQUIVALENCE PARTITIONING: Use representatives from "
                    "documented equivalence classes. Do not invent expected "
                    "outputs or undocumented invalid-input behaviour."
                )

            elif technique == "property_based":
                instructions.append(
                    "PROPERTY-BASED TESTING: Generate Hypothesis tests only "
                    "for documented properties and compatible signatures. "
                    "Inspect minimized counterexamples."
                )

                for prop in workflow.get("properties", []):
                    instructions.append(
                        f"Property: {prop['name']} — {prop['description']}"
                    )

            elif technique == "metamorphic":
                instructions.append(
                    "METAMORPHIC TESTING: Generate tests only for documented "
                    "relationships using valid inputs and meaningful "
                    "operation sequences."
                )

                for relation in workflow.get("relations", []):
                    instructions.append(
                        f"Relation: {relation['name']} — "
                        f"{relation['description']}"
                    )

    if generated_candidates:
        instructions.append(
            "\nPRE-GENERATED TESTS: The coordinator has already created "
            "these strategy-specific candidate files in tests_new/."
        )

        for candidate in generated_candidates:
            instructions.append(
                f"- {candidate['filename']} "
                f"(technique: {candidate['technique']})"
            )

        instructions.append(
            "Inspect their initial execution results. Do not create "
            "duplicate copies."
        )

    instructions.extend(_execution_instructions(execution_result))

    instructions.append(
        "\nDo not apply a technique to a function unless it appears in "
        "that function's selected generation workflows."
    )

    return "\n".join(instructions)


def _apply_shell_timeout(
    action,
    timeout_seconds=MAX_SHELL_COMMAND_TIMEOUT_SECONDS,
):
    """Wrap a shell command so its process is terminated at the time limit."""
    if not isinstance(action, dict):
        return action

    command = action.get("command")

    if not isinstance(command, str) or not command.strip():
        return action

    if type(timeout_seconds) is not int or timeout_seconds <= 0:
        raise ValueError("timeout_seconds must be a positive integer")

    wrapper = r"""
import base64
import os
import signal
import subprocess
import sys

command = base64.b64decode(sys.argv[1]).decode("utf-8")
timeout = int(sys.argv[2])

process = subprocess.Popen(
    command,
    shell=True,
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True,
    start_new_session=True,
)

try:
    output, _ = process.communicate(timeout=timeout)

    if output:
        sys.stdout.write(output)

    raise SystemExit(process.returncode)

except subprocess.TimeoutExpired:
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except (ProcessLookupError, AttributeError):
        process.kill()

    output, _ = process.communicate()

    if output:
        sys.stdout.write(output)

    print(
        f"__SHELL_COMMAND_TIMEOUT__: command exceeded {timeout} seconds",
        flush=True,
    )

    raise SystemExit(124)
"""

    encoded_command = base64.b64encode(
        command.encode("utf-8")
    ).decode("ascii")

    wrapped_command = (
        "python -c "
        + shlex.quote(wrapper)
        + " "
        + shlex.quote(encoded_command)
        + " "
        + str(timeout_seconds)
    )

    updated_action = dict(action)
    updated_action["command"] = wrapped_command

    return updated_action


def _extract_token_usage(message):
    """Extract actual OpenRouter token usage from a model message."""
    if not isinstance(message, dict):
        return None

    extra = message.get("extra", {})
    response = extra.get("response", {}) if isinstance(extra, dict) else {}
    usage = response.get("usage", {}) if isinstance(response, dict) else {}

    if not isinstance(usage, dict):
        return None

    prompt = usage.get("prompt_tokens")
    completion = usage.get("completion_tokens")
    total = usage.get("total_tokens")

    def valid_count(value):
        return type(value) is int and value >= 0

    if valid_count(total):
        return total

    if valid_count(prompt) and valid_count(completion):
        return prompt + completion

    return None


def _token_limit_exit():
    """Create the standard mini-swe-agent exit for an exhausted token budget."""
    return LimitsExceeded(
        {
            "role": "exit",
            "content": "Project token budget exhausted.",
            "extra": {
                "exit_status": "TokenBudgetExceeded",
                "submission": "",
            },
        }
    )


class StrategyAwareAgent(DefaultAgent):
    """DefaultAgent with strategy-aware instructions before model queries."""

    def __init__(
        self,
        *args,
        strategy_plan=None,
        generated_candidates=None,
        execution_result=None,
        **kwargs,
    ):
        super().__init__(*args, **kwargs)

        self.strategy_plan = strategy_plan or []
        self.generated_candidates = generated_candidates or []
        self.execution_result = execution_result
        self.project_tokens = 0
        self.token_usage_unknown = False

        self.strategy_context = _strategy_instructions(
            self.strategy_plan,
            self.generated_candidates,
            self.execution_result,
        )

    def query(self):
        """Add strategy context and enforce the cumulative project token limit."""
        if not any(
            message.get("role") == "assistant"
            for message in self.messages
        ):
            self.messages[1]["content"] += (
                "\n\n## Selected Testing Strategies\n"
                + self.strategy_context
            )

        if self.token_usage_unknown:
            raise _token_limit_exit()

        if self.project_tokens >= (
            MAX_PROJECT_TOKENS - TOKEN_BUDGET_RESERVE
        ):
            raise _token_limit_exit()

        try:
            message = super().query()

        except Exception as error:
            error_messages = getattr(error, "messages", [])

            if error_messages:
                used = _extract_token_usage(error_messages[0])

                if used is None:
                    self.token_usage_unknown = True
                else:
                    self.project_tokens += used

            raise

        used = _extract_token_usage(message)

        if used is None:
            self.token_usage_unknown = True
            raise _token_limit_exit()

        self.project_tokens += used

        print(
            f"Project token usage: "
            f"{self.project_tokens:,}/{MAX_PROJECT_TOKENS:,}"
        )

        if self.project_tokens >= MAX_PROJECT_TOKENS:
            raise _token_limit_exit()

        return message

    def execute_actions(self, message):
        """Execute model commands with the assignment shell timeout."""
        actions = message.get("extra", {}).get("actions", [])

        limited_actions = [
            _apply_shell_timeout(action)
            for action in actions
        ]

        outputs = [
            self.env.execute(action)
            for action in limited_actions
        ]

        return self.add_messages(
            *self.model.format_observation_messages(
                message,
                outputs,
                self.get_template_vars(),
            )
        )


def solve(task, model, env) -> None:
    """Run the strategy-aware testing agent."""
    prompts = yaml.safe_load(
        (Path(task.student_dir) / "prompts" / "agent.yaml").read_text()
    )

    try:
        strategy_plan = _prioritise_by_mutants(
            _get_project_analysis(env, task.package)
        )[:20]

    except Exception as error:
        strategy_plan = []
        print(f"Strategy analysis warning: {error}")

    generated_candidates = []
    execution_result = None

    try:
        requested_max_tests = max(0, int(task.max_tests))

        effective_max_tests = min(
            MAX_SUBMITTED_TESTS,
            requested_max_tests,
        )

        candidate_limit = min(30, effective_max_tests)

        generated_candidates = generate_candidate_tests(
            strategy_plan,
            max_candidates=candidate_limit,
        )

        written_candidates = _write_candidate_tests(
            env,
            generated_candidates,
            task.new_tests_dir,
        )

        print(
            f"Prepared {len(written_candidates)} strategy-specific "
            f"candidate test files."
        )

        generated_candidates = written_candidates

        if generated_candidates:
            execution_result = _run_generated_tests(
                env,
                task.new_tests_dir,
            )

            print(
                "Initial generated-test execution: "
                f"{execution_result['status']}"
            )

        else:
            print(
                "No strategy-specific candidates were written; "
                "the agent will generate documentation-grounded tests."
            )

    except Exception as error:
        generated_candidates = []

        execution_result = {
            "status": "execution_error",
            "output": str(error),
            "exit_code": None,
            "per_test_timeout": "unknown",
        }

        print(f"Candidate preparation warning: {error}")

    agent = StrategyAwareAgent(
        model,
        env,
        strategy_plan=strategy_plan,
        generated_candidates=generated_candidates,
        execution_result=execution_result,
        system_template=prompts["system_template"],
        instance_template=prompts["instance_template"],
        step_limit=(
            min(MAX_AGENT_STEPS, int(task.step_limit))
            if int(task.step_limit) > 0
            else MAX_AGENT_STEPS
        ),
        cost_limit=0,
        output_path=task.trajectory_path,
    )

    try:
        if USE_FOCUSED_LOOP:
            _focused_loop(model, env, task)
        else:
            agent.run(
                project=task.project,
                package=task.package,
                summary=task.summary,
                new_tests_dir=task.new_tests_dir,
                max_tests=effective_max_tests,
                tools=task.tools,
            )

    finally:
        try:
            _run_postcheck(env, task)
            if USE_REPAIR_CHECK and _repair_check(env, task):
                _run_postcheck(env, task)
            # Model review of failing tests (only used with the original agent loop).
            if not USE_FOCUSED_LOOP and _verify_failing_tests(model, env, task):
                _run_postcheck(env, task)

        except Exception as error:
            print(f"Postcheck warning: {error}")

        try:
            _cleanup_generated_tests(env, task.new_tests_dir)

        except Exception as error:
            print(f"Final test validation warning: {error}")

        try:
            _enforce_test_count(
                env,
                task.new_tests_dir,
                min(MAX_SUBMITTED_TESTS, effective_max_tests),
            )

        except Exception as error:
            print(f"Final test-count enforcement warning: {error}")


def _prioritise_by_mutants(plan):
    """Functions whose uncaught mutants sit on lines no existing test runs come first,
    then functions with more uncaught mutants. Those are the least-tested code."""
    def key(item):
        survivors = item.get("mutation_survivors", []) or []
        uncovered = sum(1 for m in survivors if m.get("status") == "uncovered")
        return (-uncovered, -len(survivors))
    return sorted(plan, key=key)  # stable: keeps the selector's order otherwise


VERIFY_SYSTEM = """You review one failing pytest test written for a Python project.
The project's code contains bugs, so a failing test may have found a real bug, or the test
itself may be wrong. You decide which, using only the documentation and careful reasoning.
Answer by calling the bash tool with exactly one command:
echo 'VERDICT: KEEP'   or   echo 'VERDICT: DROP'"""

VERIFY_TEMPLATE = """The test below FAILS on the project's current code.

## Test file header (imports and helpers)
```python
{header}
```

## The failing test
```python
{source}
```

## Failure output
```
{message}
```

## Documentation of the project objects the test uses
{docs}

## Your task
For every assertion in the test, work out the expected value again, step by step, from the
documentation above and plain reasoning. Do NOT trust the current output: the code may be buggy.
Check your arithmetic and counting carefully.

- KEEP if every expected value in the test clearly follows from the documentation and your own
  calculation agrees with it. Then the failure is a real bug.
- DROP if any expected value is wrong, is a guess, depends on behaviour the documentation does not
  describe, depends on timing, randomness or ordering that is not documented, or if the test misuses
  the API.
- DROP if the test's comments justify an expected value by the implementation (operators such as
  `<=`, line numbers, internal variable names, "the code does X") instead of the documentation.
- DROP if the test checks exactly-at-the-boundary behaviour (for example exactly at the expiry time)
  that the documentation does not state explicitly.

Reason briefly, then call the bash tool with echo 'VERDICT: KEEP' or echo 'VERDICT: DROP'."""


def _verdict(text):
    match = re.findall(r"VERDICT:\s*(KEEP|DROP)", text or "", flags=re.IGNORECASE)
    return match[-1].upper() if match else None


def _ask_verdict(model, prompt):
    """One short, fresh conversation. Returns 'KEEP', 'DROP' or None."""
    messages = [
        {"role": "system", "content": VERIFY_SYSTEM},
        {"role": "user", "content": prompt},
    ]
    try:
        reply = model.query(messages, max_tokens=VERIFY_MAX_COMPLETION)
    except LimitsExceeded:
        raise
    except Exception as error:  # e.g. FormatError when the model answers without the tool
        texts = []
        for message in getattr(error, "messages", []) or []:
            response = (message.get("extra", {}) or {}).get("response", {}) or {}
            for choice in response.get("choices", []):
                texts.append(str(choice.get("message", {}).get("content", "")))
        return _verdict("\n".join(texts))
    commands = " ".join(str(a.get("command", "")) for a in reply.get("extra", {}).get("actions", []))
    return _verdict(commands) or _verdict(str(reply.get("content", "")))


def _verify_failing_tests(model, env, task, target=None, limit=VERIFY_MAX_TESTS):
    """False-alarm check: ask the model, in a short fresh conversation per test, whether
    each failing test's expected values follow from the documentation. Drop the ones
    that do not. Returns True if any test was dropped."""
    script = Path(__file__).resolve().parent / "postcheck.py"
    quoted = shlex.quote(str(script))
    target = str(target or task.new_tests_dir)
    result = env.execute({"command": f"python {quoted} --failing {shlex.quote(target)}"})
    try:
        failing = json.loads(result.get("output", "").strip().splitlines()[-1])
    except (ValueError, IndexError):
        print("Failing-test check: could not list failing tests; skipping.")
        return False
    if not failing:
        print("Failing-test check: no failing tests to review.")
        return False

    kept, dropped, unsure = 0, 0, 0
    for test in failing[:limit]:
        if getattr(model, "tokens_left", VERIFY_MIN_TOKENS) < VERIFY_MIN_TOKENS:
            print("Failing-test check: token budget used up; keeping the rest.")
            break
        names = sorted(set(re.findall(r"[A-Za-z_][A-Za-z0-9_]*", test["source"] + test["header"])))
        docs_result = env.execute({
            "command": f"python {quoted} --docs {shlex.quote(task.package)} "
                       + " ".join(shlex.quote(n) for n in names[:200])
        })
        try:
            docs = json.loads(docs_result.get("output", "").strip().splitlines()[-1])
            docs_text = "\n\n".join(f"### {k}\n{v}" for k, v in docs.items())[:6000]
        except (ValueError, IndexError):
            docs_text = "(documentation unavailable)"
        prompt = VERIFY_TEMPLATE.format(header=test["header"], source=test["source"],
                                        message=test["message"], docs=docs_text or "(none found)")
        try:
            verdict = _ask_verdict(model, prompt)
        except LimitsExceeded:
            print("Failing-test check: token budget used up; keeping the rest.")
            break
        VERDICT_LOG.append({"test": test["nodeid"], "error": test["error"], "verdict": verdict})
        if verdict == "DROP":
            env.execute({"command": f"python {quoted} --remove {shlex.quote(test['file'])} "
                                    f"{shlex.quote(test['name'])}"})
            dropped += 1
        elif verdict == "KEEP":
            kept += 1
        else:
            unsure += 1  # no clear verdict: keep the test
    print(f"Failing-test check: {len(failing)} failing, kept {kept}, dropped {dropped}, "
          f"no verdict {unsure} (kept)")
    return dropped > 0


FOCUS_SYSTEM = """You are a software tester. You write pytest tests for one function of a Python project.
You reply with exactly one bash tool call that writes the complete test file, in this form:
cat > PATH << 'EOF'
...the whole test file...
EOF"""

FOCUS_TEMPLATE = """# Project: {project}
{summary}

## Function under test: `{qualname}` in `{file}`
Its code is shown below. The code may contain bugs: the docstring and the documentation are the
specification, never the code's current behaviour.
```python
{class_info}

{source}
```
{mutants}{boundaries}
## Documentation
{docs}

## How the existing tests use this class
```python
{example}
```

## Write the tests
- Write 4 to 8 small, independent test functions (`def test_...():` with plain `assert`). Each checks
  one documented promise of `{qualname}`. Focus on the unchecked lines above: edge cases, boundaries
  (empty, 0, 1, exactly at a limit, just past it), and the state after several operations.
- Import the project directly (`import {package}` or `from {package} import ...`). No relative imports,
  no `os`, `sys`, `inspect`, `pathlib` or `open()`. Never use the real clock (`time.sleep`, `time.time`):
  if the class takes a timer, pass a fake one as the existing tests do.
- Every expected value must follow from the docstring or the documentation. When it needs counting or
  arithmetic, work it out step by step in a comment above the assert. If you are not sure what the
  documentation promises, leave that test out: a wrong test costs more than a missing one.
- Never justify an expected value by the implementation (for example "timer() <= expires is True, so
  ..." or "line 670 adds 2, so ..."). If only the code tells you the answer, do not write that test.
- If the documentation does not say what happens exactly at a boundary (for example at exactly the
  expiry time, or exactly at maxsize), do not assert which side wins: test clearly inside it and
  clearly past it. You may add ONE consistency test at the exact boundary that asserts no particular
  answer, only that the different ways of observing the same fact agree with each other. Compare
  only views the documentation says show the same thing (membership `in`, item access `obj[k]` with
  its documented exception, `get`, iteration), for example:
      present = k in obj
      try:
          obj[k]
          found = True
      except KeyError:
          found = False
      assert found == present
      assert (k in list(obj)) == present
  Do not compare with sizes or counts unless the documentation says they follow the same rule.
- Defaults: if the signature or the documentation gives a default value (an argument with `=...`,
  or "if X is omitted ..." / "the default is ..."), write one test that leaves that argument out
  (or uses the documented short form, for example a decorator applied without parentheses) and
  checks the default's observable effect exactly: a reported setting, a size limit, or which
  entries remain. Use the documented default value, never one read from the code.
- A missing key or value raises the documented exception (for example KeyError); check it with
  `pytest.raises` instead of expecting False or None.
- Assert exact results and the full state afterwards (for example `list(s) == [1, 2, 3]`, the exact
  returned value, the exact size), not only a length or a truthy value: weak asserts miss bugs.
- If the function would return the same values even when it is wrong (for example caching or
  memoization: a cached function returns the same result either way), check the documented
  observable effects instead: how many times the wrapped function really ran (count calls in a
  list or counter), documented statistics or info objects, sizes, and which entries remain.
- Make sure every unchecked line listed above actually runs in at least one test: look at the
  conditions in the code that lead to it (an argument value, a call form, a state) and set them up.
- Do not call private names (starting with `_`) or check private attributes{helpers}. If the
  function under test is private, test it through the public methods that use it (for example `add`,
  `update` or item access), with enough data to reach the unchecked lines.

Reply with one bash tool call: cat > {path} << 'EOF' ... EOF"""

REACH_TEMPLATE = """{prompt}

## Lines your first tests did not reach
Your first test file called `{qualname}` but never executed these lines, so a bug on them cannot
be found:
{lines}

Write a NEW complete test file with 3 to 6 tests that make these lines run. Choose the arguments,
call form or earlier operations that make the listed conditions true. Do not repeat the earlier
tests. Expected values still come only from the documentation.

Your earlier tests, for reference:
```python
{code}
```

Reply with one bash tool call: cat > {path} << 'EOF' ... EOF"""

SECOND_TEMPLATE = """{prompt}

## Tests already written for this function
```python
{code}
```

Write a NEW complete test file with 4 to 8 DIFFERENT tests: other input values and sizes, longer
sequences of operations, interactions with other methods of the class, and documented edge cases the
tests above do not cover. Do not repeat those tests. Expected values still come only from the
documentation.

Reply with one bash tool call: cat > {path} << 'EOF' ... EOF"""

REPAIR_TEMPLATE = """{prompt}

## Your previous file did not run because of a mistake in the test (not a bug in the project)
```
{error}
```
Previous file:
```python
{code}
```
Write the corrected complete file. Fix the mistake (wrong import, wrong argument, wrong API use).
Keep expected values that follow from the documentation; never change an expected value just to
match the current output."""


def _extract_code(reply=None, error=None):
    """The test file from a heredoc in the tool call, or from a code block in the text."""
    texts = []
    if reply is not None:
        texts += [str(a.get("command", "")) for a in reply.get("extra", {}).get("actions", [])]
        texts.append(str(reply.get("content", "") or ""))
    if error is not None:
        for message in getattr(error, "messages", []) or []:
            response = (message.get("extra", {}) or {}).get("response", {}) or {}
            for choice in response.get("choices", []):
                texts.append(str(choice.get("message", {}).get("content", "") or ""))
    for text in texts:
        match = re.search(r"<<\s*['\"]?(\w+)['\"]?[^\n]*\n(.*?)\n\1\s*$", text, re.S | re.M)
        if match:
            return match.group(2)
    for text in texts:
        blocks = re.findall(r"```(?:python)?\n(.*?)```", text, re.S)
        if blocks:
            return max(blocks, key=len)
    return None


def _ask_for_tests(model, prompt):
    messages = [{"role": "system", "content": FOCUS_SYSTEM},
                {"role": "user", "content": prompt}]
    try:
        reply = model.query(messages, max_tokens=FOCUS_MAX_COMPLETION)
    except LimitsExceeded:
        raise
    except Exception as error:  # FormatError: answered without the tool; try the text
        return _extract_code(error=error)
    return _extract_code(reply=reply)


def _write_file(env, path, content):
    encoded = base64.b64encode(content.encode("utf-8")).decode("ascii")
    code = ("import base64, sys; from pathlib import Path; "
            "Path(sys.argv[1]).write_bytes(base64.b64decode(sys.argv[2]))")
    env.execute({"command": f"python -c {shlex.quote(code)} {shlex.quote(path)} {encoded}"})


def _json_from(env, command):
    output = env.execute({"command": command}).get("output", "").strip()
    for candidate in (output, output.splitlines()[-1] if output else ""):
        try:
            return json.loads(candidate)
        except ValueError:
            continue
    return None


def _focus_targets(env, task):
    """Functions to test, least-tested first, from the mutation analysis cache."""
    tool = Path(__file__).resolve().parent / "tools" / "mutants"
    data = _json_from(env, f"python {shlex.quote(str(tool))} --target {shlex.quote(task.package)} "
                           f"--time 1 --top {FOCUS_MAX_TARGETS} --json") or {}
    # Functions nested inside a function (e.g. a decorator's wrapper) cannot be called
    # directly: test the public function that contains them, with their mutants.
    units = {}
    for f in data.get("functions", []):
        parts = f["function"].split(".")
        unit = parts[0] if parts[0][:1].islower() else ".".join(parts[:2])
        entry = units.setdefault((f["file"], unit), [])
        entry.extend(f.get("survived", []) or [])
    targets = []
    for (file, unit), survivors in units.items():
        uncovered = sum(1 for m in survivors if m.get("status") == "uncovered")
        targets.append((-uncovered, -len({m.get("line") for m in survivors}), file, unit, survivors))
    targets.sort(key=lambda t: t[:2])
    result = []
    for t in targets:
        target = {"file": t[2], "qualname": t[3], "survivors": t[4]}
        result.extend(_split_by_inner_function(env, target) if FOCUS_SPLIT_BRANCHES else [target])
    return result


def _split_by_inner_function(env, target):
    """A function that builds different inner functions on different branches (a decorator
    choosing a wrapper by its options, a factory) gets one target per inner function with
    unchecked lines, so each branch gets its own tests instead of sharing one short file."""
    survivors = target["survivors"]
    if len({m.get("line") for m in survivors}) < 2:
        return [target]
    focus = Path(__file__).resolve().parent / "focus.py"
    inner = _json_from(env, f"python {shlex.quote(str(focus))} inner "
                            f"{shlex.quote(target['file'])} {shlex.quote(target['qualname'])}") or []
    leaves = [f for f in inner if not any(
        g is not f and f["start"] < g["start"] and g["end"] <= f["end"] for g in inner)]
    if not leaves:
        return [target]
    groups = {}
    for m in survivors:
        line = m.get("line") or 0
        home = next((f for f in leaves if f["start"] <= line <= f["end"]), None)
        groups.setdefault(home["start"] if home else None, (home, []))[1].append(m)
    if len(groups) < 2:
        return [target]
    ordered = sorted(groups.values(), key=lambda g: -len({m.get("line") for m in g[1]}))
    keep, rest = ordered[:SPLIT_MAX_PARTS], ordered[SPLIT_MAX_PARTS:]
    for _home, extra in rest:  # fold the smallest groups into the largest one
        keep[0][1].extend(extra)
    parts = []
    for home, group in keep:
        part = dict(target, survivors=group)
        if home is not None:
            path = " -> ".join(f"`{c}`" for c in home["conditions"]) or "always"
            part["branch"] = (f"the inner function `{home['name']}` (lines {home['start']}-{home['end']}), "
                              f"which is the one used when: {path}")
            part["slug_suffix"] = f"{home['name']}_{home['start']}"
        parts.append(part)
    return parts


def _plain_targets(env, task):
    """Ablation: public functions and methods in source order, with no mutation information."""
    focus = Path(__file__).resolve().parent / "focus.py"
    items = _json_from(env, f"python {shlex.quote(str(focus))} list {shlex.quote(task.package)}") or []
    return [{"file": i["file"], "qualname": i["qualname"], "survivors": []} for i in items][:FOCUS_MAX_TARGETS]


def _boundaries_for(env, file, source_lines):
    tool = Path(__file__).resolve().parent / "tools" / "boundary_analysis"
    data = _json_from(env, f"python {shlex.quote(str(tool))} {shlex.quote(file)}") or {}
    found = []
    for result in data.get("results", []):
        for b in result.get("boundaries", []):
            if b.get("line") in source_lines:
                found.append(f"- line {b.get('line')}: `{b.get('expression')}` compared with "
                             f"{b.get('boundary')} -> try {b.get('candidates')}")
    return found[:8]


def _write_check_repair(model, env, task, prompt, path, entry, check):
    """Ask for a test file, save it, run it, give one repair attempt if tests crash.
    Returns the code written (or None)."""
    code = _ask_for_tests(model, prompt)
    entry["written"] = bool(code)
    if not code:
        return None
    _write_file(env, path, code)
    result = _json_from(env, f"python {check} --check {shlex.quote(path)}") or {}
    crashes = [t for t in result.get("failing", []) if t.get("error") in CRASH_ERRORS]
    if result.get("broken") or crashes:
        error = result.get("collection_error") or "\n\n".join(
            f"{t['name']}: {t['message']}" for t in crashes[:4])
        entry["repaired"] = True
        fixed = _ask_for_tests(model, REPAIR_TEMPLATE.format(
            prompt=prompt, error=error[:2500], code=code[:5000]))
        if fixed:
            code = fixed
            _write_file(env, path, fixed)
            result = _json_from(env, f"python {check} --check {shlex.quote(path)}") or {}
    entry["tests"] = result.get("total", 0)
    entry["failing"] = len(result.get("failing", []))
    if FOCUS_VERIFY_PER_FILE and result.get("failing") and not result.get("broken"):
        _verify_failing_tests(model, env, task, target=path, limit=FOCUS_VERIFY_PER_FILE)
    return code


def _unreached_lines(env, task, target, test_path, focus):
    """The function's unchecked lines that the new test file never executes, each with the
    branch conditions that lead to it (coverage-guided test generation)."""
    executed = _json_from(env, f"python {focus} coverage {shlex.quote(task.package)} "
                               f"{shlex.quote(test_path)}")
    if executed is None:
        return []
    executed = set(executed)
    lines = sorted({m["line"] for m in target["survivors"]
                    if f"{target['file']}:{m['line']}" not in executed})[:6]
    if not lines:
        return []
    conds = _json_from(env, f"python {focus} conditions {shlex.quote(target['file'])} "
                            f"{shlex.quote(target['qualname'])} {','.join(map(str, lines))}") or {}
    described = []
    for line in lines:
        path = conds.get(str(line)) or []
        when = " -> ".join(f"`{c}`" for c in path) if path else "(always, once the function runs)"
        described.append(f"- line {line}: runs only when {when}")
    return described


def _focused_loop(model, env, task):
    """One short conversation per function: write tests, run them, fix tests that crash,
    then have each failing test checked against the documentation (_verify_failing_tests)."""
    here = Path(__file__).resolve().parent
    focus = shlex.quote(str(here / "focus.py"))
    check = shlex.quote(str(here / "postcheck.py"))
    log = []
    first_tries = []
    targets = _focus_targets(env, task) if FOCUS_USE_MUTANTS else _plain_targets(env, task)
    # Private helpers the project's own tests rely on (e.g. a consistency self-check) are
    # fair to use: they make internal state observable.
    helpers = _json_from(env, f"python {focus} helpers {shlex.quote(task.package)}") or []
    helpers_note = (", except these helpers that the existing tests also use: "
                    + ", ".join(f"`{h}()`" for h in helpers)) if helpers else ""
    print(f"Focused loop: {len(targets)} functions with uncaught mutants")
    for number, target in enumerate(targets, 1):
        if getattr(model, "tokens_left", FOCUS_MIN_TOKENS) < FOCUS_MIN_TOKENS:
            print("Focused loop: token budget nearly used; stopping.")
            break
        entry = {"function": target["qualname"]}
        log.append(entry)
        ctx = _json_from(env, f"python {focus} context {shlex.quote(task.package)} "
                              f"{shlex.quote(target['file'])} {shlex.quote(target['qualname'])}")
        if not ctx or not ctx.get("source"):
            entry["skipped"] = "no source"
            continue
        start = next((m["line"] for m in target["survivors"]), 0)
        span = set(range(start - 60, start + 60))
        mutant_lines = []
        for m in target["survivors"][:6]:
            note = " (no existing test even runs this line)" if m.get("status") == "uncovered" else ""
            mutant_lines.append(f"- line {m.get('line')}: `{m.get('code')}` - changing {m.get('change')} "
                                f"is not detected by any existing test{note}")
        mutants = ("\n## Lines the existing tests do not check (mutation analysis)\n"
                   "A bug is most likely on one of these lines, so the code there may be WRONG. Write tests\n"
                   "that exercise these lines, but take the expected result from the documentation, never\n"
                   "from what these lines compute.\n"
                   + "\n".join(mutant_lines) + "\n") if (mutant_lines and FOCUS_USE_MUTANTS) else ""
        bounds = _boundaries_for(env, target["file"], span)
        boundaries = ("\n## Boundary values found in this code\n" + "\n".join(bounds) + "\n") if bounds else ""
        if target.get("branch"):
            mutants += (f"\n## The part of `{target['qualname']}` to test in this file\n"
                        f"Test {target['branch']}. Every test must call `{target['qualname']}` with the "
                        f"arguments or setup that make those conditions true, so this inner function is "
                        f"the one that runs. Other branches are tested in other files. If the documentation "
                        f"does not describe this case, only assert what the documentation still fixes "
                        f"(for example the wrapped function's results and how often it really ran), or "
                        f"write fewer tests.\n")
        slug = re.sub(r"[^a-z0-9]+", "_", (target["qualname"] + "_" + target.get("slug_suffix", "")
                                           ).lower()).strip("_")[:48]
        path = f"{task.new_tests_dir}/test_focus_{number:02d}_{slug}.py"
        prompt = FOCUS_TEMPLATE.format(
            project=task.project, summary=task.summary, qualname=target["qualname"],
            file=target["file"], class_info=ctx.get("class_info", ""), source=ctx["source"],
            mutants=mutants, boundaries=boundaries, docs=ctx.get("docs") or "(no passages found)",
            example=ctx.get("example") or "(none)", package=task.package, path=path,
            helpers=helpers_note)
        try:
            code = _write_check_repair(model, env, task, prompt, path, entry, check)
            if code:
                first_tries.append((number, target, prompt, path, code, entry))
            if code and FOCUS_REACH_PASS and target["survivors"] \
                    and getattr(model, "tokens_left", 10 ** 9) > 2 * FOCUS_MIN_TOKENS:
                unreached = _unreached_lines(env, task, target, path, focus)
                entry["unreached"] = len(unreached)
                if unreached:
                    reach_path = path[:-3] + "_reach.py"
                    reach_prompt = REACH_TEMPLATE.format(
                        prompt=prompt.rsplit("\nReply with one bash tool call", 1)[0],
                        qualname=target["qualname"], lines="\n".join(unreached),
                        code=code[:2500], path=reach_path)
                    reach_entry = {}
                    _write_check_repair(model, env, task, reach_prompt, reach_path, reach_entry, check)
                    entry["reach_tests"] = reach_entry.get("tests", 0)
        except LimitsExceeded:
            print("Focused loop: token budget used up.")
            break
        print(f"Focused loop {number}/{len(targets)} {target['qualname']}: "
              f"{entry.get('tests', 0)} tests, {entry.get('failing', 0)} failing; "
              f"{getattr(model, 'tokens_left', '?')} tokens left")
    # Second tries, most promising functions first, while the budget lasts.
    if FOCUS_SECOND_TRIES:
        for number, target, prompt, path, code, entry in first_tries:
            if getattr(model, "tokens_left", 0) < 2 * FOCUS_MIN_TOKENS:
                print("Second tries: token budget nearly used; stopping.")
                break
            # Named to sort after every first-try file: if the 300-test limit forces files to
            # be dropped (from the end, alphabetically), second tries go first.
            try_path = path.replace("/test_focus_", "/test_try2_")
            second = SECOND_TEMPLATE.format(
                prompt=prompt.rsplit("\nReply with one bash tool call", 1)[0],
                code=code[:3000], path=try_path)
            try_entry = {}
            try:
                _write_check_repair(model, env, task, second, try_path, try_entry, check)
            except LimitsExceeded:
                print("Second tries: token budget used up.")
                break
            entry["try2_tests"] = try_entry.get("tests", 0)
            print(f"Second try {target['qualname']}: {try_entry.get('tests', 0)} tests; "
                  f"{getattr(model, 'tokens_left', '?')} tokens left")
    try:
        Path(task.trajectory_path).write_text(json.dumps(
            {"focused_loop": log, "verdicts": VERDICT_LOG}, indent=1))
    except Exception:
        pass


REPAIR_LOG = {}


def _repair_check(env, task):
    """Drop failing new tests that no single small code change can explain (see
    repaircheck.py). Returns True if any test was dropped."""
    here = Path(__file__).resolve().parent
    script = shlex.quote(str(here / "repaircheck.py"))
    tests = shlex.quote(str(task.new_tests_dir))
    data, last = None, None
    for _ in range(REPAIR_MAX_CALLS):
        data = _json_from(env, f"python {script} {tests} --time 60")
        if data:
            last = data
            if data.get("done"):
                break
        # No output means the call was cut off: progress is saved, so just call again.
    data = last
    if data and data.get("error"):
        print(f"Repair check: skipped ({data['error']})")
        return False
    if not data or (not data.get("done") and not data.get("known_done")):
        # Safety net: unchecked failing tests are mostly false alarms, so drop them all.
        failing = (data or {}).get("failing") or _failing_now(env, task)
        print(f"Repair check: could not finish; dropping all {len(failing)} failing tests to be safe.")
        data = {"failing": failing, "repairable": {}, "done": False}
        REPAIR_LOG.update({"finished": False, "fallback": "dropped all failing tests"})
    if not data.get("done"):
        print("Repair check: unjudged mutants left, but every known one was tried; deciding now.")
    failing = data.get("failing", [])
    repairable = data.get("repairable", {})
    drop = {}
    for nodeid in failing:
        if nodeid not in repairable:
            file, _, rest = nodeid.partition("::")
            name = "::".join(part.split("[")[0] for part in rest.split("::"))
            drop.setdefault(file, set()).add(name)
    check = shlex.quote(str(here / "postcheck.py"))
    for file, names in drop.items():
        env.execute({"command": f"python {check} --remove {shlex.quote(file)} "
                                + " ".join(shlex.quote(n) for n in sorted(names))})
    dropped = sum(len(n) for n in drop.values())
    REPAIR_LOG.update({"failing": len(failing), "repairable": len(repairable), "dropped": dropped,
                       "finished": bool(data.get("done")), "tried": data.get("tried"),
                       "candidates": data.get("candidates"), "repairs": repairable})
    print(f"Repair check: {len(failing)} failing tests, {len(repairable)} explained by a small "
          f"code change (kept), {dropped} not explained (dropped)")
    _save_repair_log(task)
    return dropped > 0


def _failing_now(env, task):
    """Node ids of new tests that fail on the current code (for the safety net)."""
    check = Path(__file__).resolve().parent / "postcheck.py"
    found = _json_from(env, f"python {shlex.quote(str(check))} --failing "
                            f"{shlex.quote(str(task.new_tests_dir))}") or []
    return [t["nodeid"] for t in found]


def _save_repair_log(task):
    try:
        trajectory = Path(task.trajectory_path)
        log = json.loads(trajectory.read_text()) if trajectory.exists() else {}
        log["repair_check"] = REPAIR_LOG
        trajectory.write_text(json.dumps(log, indent=1))
    except Exception:
        pass


def _run_postcheck(env, task):
    """Remove broken new tests (unloadable, crashing, slow or flaky): see postcheck.py."""
    script = Path(__file__).resolve().parent / "postcheck.py"
    result = env.execute({
        "command": (
            f"python {shlex.quote(str(script))} "
            f"{shlex.quote(str(task.new_tests_dir))} {shlex.quote(task.package)}"
        )
    })
    print(result.get("output", "").strip())


def _count_collected_tests(env, output_dir):
    """Return pytest's collected test-item count."""
    import re

    result = env.execute({
        "command": (
            "python -m pytest --collect-only -q "
            + shlex.quote(str(output_dir))
        )
    })

    output = result.get("output", "")
    exit_code = result.get("returncode", result.get("exit_code"))

    match = re.search(
        r"(\d+) tests? collected",
        output,
    )

    if match:
        return int(match.group(1))

    if "no tests collected" in output.lower():
        return 0

    if exit_code not in (0, None):
        raise RuntimeError(
            "Could not collect generated tests: " + output[-4000:]
        )

    raise RuntimeError(
        "Could not determine pytest collection count: " + output[-4000:]
    )


def _enforce_test_count(env, output_dir, maximum=MAX_SUBMITTED_TESTS):
    """Remove excess test files until the collected count is within limit."""
    if type(maximum) is not int or maximum < 0:
        raise ValueError("maximum must be a non-negative integer")

    count = _count_collected_tests(env, output_dir)

    if count <= maximum:
        print(f"Test submission count: {count}/{maximum}")
        return count

    print(
        f"Test limit exceeded ({count}/{maximum}). "
        "Removing excess generated test files."
    )

    while count > maximum:
        command = (
            "python -c "
            + shlex.quote(
                "from pathlib import Path; "
                f"directory = Path({str(output_dir)!r}); "
                "files = sorted(directory.glob('test_*.py'), reverse=True); "
                "print(files[0] if files else 'NO_FILES'); "
                "files[0].unlink() if files else None"
            )
        )

        result = env.execute({"command": command})
        output = result.get("output", "").strip()

        if not output or output == "NO_FILES":
            raise RuntimeError(
                "Unable to reduce the collected test count safely."
            )

        count = _count_collected_tests(env, output_dir)

    print(f"Final test submission count: {count}/{maximum}")
    return count


def _cleanup_generated_tests(env, output_dir):
    """Remove unsafe or structurally invalid generated test files."""
    listing_code = (
        "import base64, json; "
        "from pathlib import Path; "
        "import sys; "
        "directory = Path(sys.argv[1]); "
        "directory.mkdir(parents=True, exist_ok=True); "
        "files = [{'name': p.name, "
        "'content': base64.b64encode(p.read_bytes()).decode(), "
        "'symlink': p.is_symlink()} "
        "for p in sorted(directory.glob('test_*.py'))]; "
        "print(base64.b64encode(json.dumps(files).encode()).decode())"
    )

    result = env.execute({
        "command": (
            "python -c "
            + shlex.quote(listing_code)
            + " "
            + shlex.quote(str(output_dir))
        )
    })

    output = result.get("output", "").strip()

    try:
        files = json.loads(
            base64.b64decode(output.splitlines()[-1]).decode("utf-8")
        )

    except Exception as error:
        raise RuntimeError(
            "Could not safely inspect generated test files."
        ) from error

    rejected = []

    for item in files:
        filename = item.get("name", "")

        safe_name = (
            isinstance(filename, str)
            and filename.startswith("test_")
            and filename.endswith(".py")
            and Path(filename).name == filename
            and "/" not in filename
            and "\\" not in filename
        )

        if not safe_name or item.get("symlink"):
            rejected.append(filename)
            continue

        try:
            content = base64.b64decode(
                item["content"], validate=True
            ).decode("utf-8")

        except Exception:
            rejected.append(filename)
            continue

        valid, problems = validate_test_source(content)

        if not valid:
            rejected.append(filename)

            print(
                f"Removing invalid test {filename}: "
                + "; ".join(problems)
            )

    if rejected:
        remove_code = (
            "from pathlib import Path; "
            "import sys; "
            "directory = Path(sys.argv[1]); "
            "names = sys.argv[2:]; "
            "[(directory / n).unlink() for n in names "
            "if Path(n).name == n and n.startswith('test_') "
            "and n.endswith('.py') and "
            "((directory / n).is_file() or "
            "(directory / n).is_symlink())]; "
            "print('Removed', len(names), 'invalid test file(s)')"
        )

        removal = env.execute({
            "command": (
                "python -c "
                + shlex.quote(remove_code)
                + " "
                + shlex.quote(str(output_dir))
                + " "
                + " ".join(shlex.quote(n) for n in rejected)
            )
        })

        print(removal.get("output", ""))

    accepted_count = len(files) - len(rejected)

    print(
        f"Generated-test validation: {accepted_count} accepted, "
        f"{len(rejected)} removed."
    )

    return accepted_count