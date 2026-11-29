"""Strategy-coordinated software testing agent."""

import base64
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
TOKEN_BUDGET_RESERVE = 50_000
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
        "--time 20 --top 12 --json"
    )

    try:
        result = env.execute({"command": command})
        output = result.get("output", "")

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

    # Person B's metamorphic tool groups relationships by file.
    relations_by_operation = {}

    for file_data in metamorphic_analysis.get("results", []):
        if not isinstance(file_data, dict):
            continue

        file_path = file_data.get("file")

        for relation in file_data.get("relationships", []):
            if not isinstance(relation, dict):
                continue

            for operation in relation.get("operations", []):
                relations_by_operation.setdefault(
                    (file_path, relation.get("class"), operation), []
                ).append(relation)

    # Attach available evidence to each analyzed function.
    for function in analyses:
        filename = function.get("file")
        name = function.get("function")

        raw_specifications = documented.get((filename, name), [])
        function["specification_evidence"] = [
            spec for spec in raw_specifications
            if not spec.get("class")
            or spec.get("class") == function.get("class_name")
        ]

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
            relations_by_operation.get(
                (filename, function.get("class_name"), name), []
            )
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

            class_name = function.get("class_name")
            qualified_name = (
                f"{class_name}.{name}" if class_name else name
            )

            # Require the correct class, not just a shared method name.
            same_function = mutation_name == qualified_name

            if same_file and same_function:
                mutation_survivors.extend(
                    mutation_function.get("survived", [])
                )

        function["mutation_survivors"] = mutation_survivors

    plan = build_test_plan({"valid_python": True, "functions": analyses})

    # Preserve evidence collected by the analysis tools.
    evidence_fields = (
        "specification_evidence",
        "source_boundary_candidates",
        "metamorphic_suggestions",
        "mutation_survivors",
    )

    for item in plan:
        for function in analyses:
            if (
                item.get("function") == function.get("function")
                and item.get("file") == function.get("file")
                and item.get("class_name") == function.get("class_name")
            ):
                for field in evidence_fields:
                    item[field] = function.get(field, [])
                break

    print(
        "Analysis evidence: "
        f"{sum(bool(item.get('specification_evidence')) for item in plan)} documented APIs, "
        f"{sum(len(item.get('source_boundary_candidates', [])) for item in plan)} source boundaries, "
        f"{sum(len(item.get('metamorphic_suggestions', [])) for item in plan)} metamorphic suggestions; "
        f"{sum(len(item.get('generation_workflows', [])) for item in plan)} ready workflows; "
        f"{sum(len(item.get('mutation_survivors', [])) for item in plan)} matched mutation survivors."
    )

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

            change = survivor.get("change", "")

            if any(op in change for op in ("< -> <=", "<= -> <", "> -> >=", ">= -> >")):
                instructions.append(
                    "MUTATION TARGET: Exercise the exact documented "
                    "boundary and nearby valid values."
                )
            elif "in -> not in" in change or "not in -> in" in change:
                instructions.append(
                    "MUTATION TARGET: Check both present and absent "
                    "members, including state changes after insertion "
                    "and removal when supported."
                )
            elif "and -> or" in change or "or -> and" in change:
                instructions.append(
                    "MUTATION TARGET: Exercise independently true and "
                    "false conditions using documented input states."
                )
            elif any(
                mutation in change
                for mutation in (
                    "+= -> -=",
                    "-= -> +=",
                    "+ -> -",
                    "- -> +",
                    "* -> /",
                    "/ -> *",
                )
            ):
                instructions.append(
                    "MUTATION TARGET: Exercise accumulation over "
                    "multiple elements with independently established "
                    "expected results."
                )
            elif "not ->" in change:
                instructions.append(
                    "MUTATION TARGET: Check both sides of the negated "
                    "condition through supported public operations."
                )

        workflows = item.get("generation_workflows", [])

        if not workflows:
            instructions.append(
                "No deterministic generation workflow is ready. "
                "You may still use specification evidence, boundary "
                "suggestions, and metamorphic relationships to design "
                "tests after verifying the public API contract. "
                "Do not treat source comparisons or method names "
                "alone as proof of expected behavior."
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
        "\nGeneration workflows indicate which techniques can be "
        "generated automatically. For additional AI-generated tests, "
        "use supported specification evidence and validated testing "
        "relationships even if no deterministic workflow is ready. "
        "Never invent expected results, exceptions, or preconditions."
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



def _restore_protected_tests(env, output_dir, sources):
    """Put back accepted deterministic tests after model commands finish."""
    if not sources:
        return 0
    payload = base64.b64encode(json.dumps(sources).encode()).decode()
    script = """
import base64, json, os, sys, tempfile
from pathlib import Path
folder = Path(sys.argv[1])
data = json.loads(base64.b64decode(sys.argv[2]).decode())
folder.mkdir(parents=True, exist_ok=True)
for name, content in data.items():
    if (not isinstance(name, str) or not name.startswith('test_agent_')
            or not name.endswith('.py') or '/' in name or chr(92) in name
            or not isinstance(content, str)):
        raise ValueError('Unsafe protected candidate')
    handle, temporary = tempfile.mkstemp(prefix='.restore-', dir=folder)
    try:
        with os.fdopen(handle, 'w', encoding='utf-8') as stream:
            stream.write(content)
        os.replace(temporary, folder / name)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)
print('RESTORED:' + str(len(data)))
"""
    result = env.execute(_apply_shell_timeout({"command":
        "python -c " + shlex.quote(script)
        + " " + shlex.quote(str(output_dir))
        + " " + shlex.quote(payload)
    }))
    output = result.get("output", "")
    rc = result.get("returncode", result.get("exit_code"))
    if rc not in (None, 0) or f"RESTORED:{len(sources)}" not in output:
        raise RuntimeError("Protected test restoration failed: " + output[-1500:])
    print(f"Restored {len(sources)} original deterministic test files.")
    return len(sources)

def _filter_ai_tests_against_reference(env, output_dir, protected_sources):
    """Reject AI tests failing on the reference, only if protected tests pass."""
    if not protected_sources:
        print("AI reference filter skipped: no protected baseline.")
        return []

    script = r'''
import json
import subprocess
import sys
from pathlib import Path

directory = Path(sys.argv[1])
protected = set(json.loads(sys.argv[2]))
if not directory.is_dir():
    print('PHASE13_JSON:' + json.dumps({'status': 'skipped', 'reason': 'missing directory'}))
    raise SystemExit(0)
protected_paths = []
for name in sorted(protected):
    if (not name.startswith('test_agent_') or not name.endswith('.py')
            or '/' in name or chr(92) in name
            or not (directory / name).is_file()
            or (directory / name).is_symlink()):
        print('PHASE13_JSON:' + json.dumps({'status': 'skipped', 'reason': 'missing protected test'}))
        raise SystemExit(0)
    protected_paths.append(str(directory / name))

def run_pytest(paths, seconds):
    try:
        result = subprocess.run(
            [sys.executable, '-m', 'pytest', '-q', '--tb=short',
             '--disable-warnings', '-p', 'no:cacheprovider', *paths],
            capture_output=True, text=True, timeout=seconds,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    if result.returncode != 0 and len(paths) > 1:
        print('PHASE13_BASELINE_STDOUT:')
        print(result.stdout[-4000:])
        print('PHASE13_BASELINE_STDERR:')
        print(result.stderr[-2000:])
    return result.returncode

# No test is removed unless the known deterministic baseline passes.
baseline_status = run_pytest(protected_paths, 65)
if baseline_status != 0:
    print('PHASE13_JSON:' + json.dumps({
        'status': 'skipped', 'reason': 'protected baseline not passing',
        'baseline_exit_code': baseline_status,
        'reference_cwd': str(Path.cwd()),
        'protected_paths': protected_paths,
    }))
    raise SystemExit(0)
removed, kept, uncertain = [], [], []
for candidate in sorted(directory.glob('test_*.py')):
    if candidate.name in protected or candidate.is_symlink():
        continue
    status = run_pytest([str(candidate)], 35)
    if status == 0:
        kept.append(candidate.name)
    elif status == 1:
        candidate.unlink()
        removed.append(candidate.name)
    else:
        uncertain.append(candidate.name)
print('PHASE13_JSON:' + json.dumps({
    'status': 'checked', 'removed': removed, 'kept': kept,
    'uncertain': uncertain,
}))
'''
    command = (
        'python -c ' + shlex.quote(script)
        + ' ' + shlex.quote(str(output_dir))
        + ' ' + shlex.quote(json.dumps(sorted(protected_sources)))
    )
    result = env.execute(_apply_shell_timeout({'command': command}))
    output = result.get('output', '')
    marker = 'PHASE13_JSON:'
    payload = next(
        (line.partition(marker)[2] for line in reversed(output.splitlines())
         if line.startswith(marker)),
        None,
    )
    if payload is None:
        print('AI reference filter skipped: no usable result.')
        return []
    try:
        report = json.loads(payload)
    except (TypeError, ValueError):
        print('AI reference filter skipped: malformed result.')
        return []
    if report.get('status') != 'checked':
        print('AI reference filter skipped:', report.get('reason', 'unknown'))
        if 'baseline_exit_code' in report:
            print('Phase 13 diagnostic output:', output[-6500:])
            print('Baseline exit code:', report['baseline_exit_code'])
            print('Reference working directory:', report.get('reference_cwd'))
            print('Protected paths:', report.get('protected_paths'))
        return []
    removed = report.get('removed', [])
    print(f'AI reference filter removed {len(removed)} failing file(s); '
          f'kept {len(report.get("kept", []))} passing file(s); '
          f'{len(report.get("uncertain", []))} uncertain file(s).')
    for name in removed:
        print('Removed reference-failing AI test:', name)
    return removed


def _retain_protected_tests(env, output_dir, protected_sources):
    """Keep only protected deterministic tests when no oracle is available."""
    allowed = sorted(protected_sources)

    script = r"""
import json
import sys
from pathlib import Path

directory = Path(sys.argv[1])
allowed = set(json.loads(sys.argv[2]))

if not directory.is_dir():
    raise SystemExit("Test directory missing")

removed = []

for path in directory.rglob("*.py"):
    relative = path.relative_to(directory).as_posix()

    if relative not in allowed:
        path.unlink()
        removed.append(relative)

remaining = {
    p.relative_to(directory).as_posix()
    for p in directory.rglob("*.py")
}

if remaining != allowed:
    raise SystemExit("Protected tests missing")

print("SAFE_SELECTION:" + json.dumps(removed))
"""

    command = (
        "python -c " + shlex.quote(script)
        + " " + shlex.quote(str(output_dir))
        + " " + shlex.quote(json.dumps(allowed))
    )

    result = env.execute(_apply_shell_timeout({"command": command}))
    output = result.get("output", "")

    if "SAFE_SELECTION:" not in output:
        raise RuntimeError("Safe test selection failed: " + output[-1000:])

    removed = json.loads(output.split("SAFE_SELECTION:")[-1].splitlines()[0])
    print(f"Safe mode: removed {len(removed)} unverified AI files.")
    return removed


def solve(task, model, env) -> None:
    """Run the strategy-aware testing agent."""
    prompts = yaml.safe_load(
        (Path(task.student_dir) / "prompts" / "agent.yaml").read_text()
    )

    try:
        # Keep full analysis available to deterministic generators. The first
        # 20 entries only limit the context sent to the language model.
        analysis_plan = _get_project_analysis(env, task.package)
        # Prioritize documented, actionable testing evidence for the AI.
        # Keep the complete plan for deterministic test generation.
        strategy_plan = sorted(
            analysis_plan,
            key=lambda item: (
                bool(item.get("specification_evidence")),
                bool(item.get("source_boundary_candidates")),
                bool(item.get("metamorphic_suggestions")),
                sum(
                    survivor.get("status") == "uncovered"
                    for survivor in item.get("mutation_survivors", [])
                ),
                len(item.get("mutation_survivors", [])),
                item.get("risk", {}).get("score", 0),
            ),
            reverse=True,
        )[:20]

    except Exception as error:
        analysis_plan = []
        strategy_plan = []
        print(f"Strategy analysis warning: {error}")

    generated_candidates = []
    protected_sources = {}
    execution_result = None

    try:
        requested_max_tests = max(0, int(task.max_tests))

        effective_max_tests = min(
            MAX_SUBMITTED_TESTS,
            requested_max_tests,
        )

        candidate_limit = min(30, effective_max_tests)

        generated_candidates = generate_candidate_tests(
            analysis_plan,
            max_candidates=candidate_limit,
        )

        original_candidates = generated_candidates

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
        accepted = {item['filename'] for item in written_candidates}
        protected_sources = {
            item['filename']: item['source']
            for item in original_candidates
            if item.get('filename') in accepted
        }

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

    import os

    if os.environ.get("AGENT_ALLOW_UNVERIFIED_AI") != "1" and protected_sources:
        print(
            "Deterministic-only mode: skipping AI generation; "
            f"preserving {len(protected_sources)} test files."
        )
        _restore_protected_tests(env, task.new_tests_dir, protected_sources)
        _cleanup_generated_tests(env, task.new_tests_dir)
        _retain_protected_tests(env, task.new_tests_dir, protected_sources)
        _enforce_test_count(
            env,
            task.new_tests_dir,
            min(MAX_SUBMITTED_TESTS, effective_max_tests),
        )
        return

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
            _restore_protected_tests(env, task.new_tests_dir, protected_sources)
        except Exception as error:
            print(f'Protected test restoration warning: {error}')

        try:
            _cleanup_generated_tests(env, task.new_tests_dir)

        except Exception as error:
            print(f"Final test validation warning: {error}")

        try:
            import os

            if os.environ.get("AGENT_ALLOW_UNVERIFIED_AI") == "1":
                print("Experimental mode: retaining AI-generated tests.")
            elif protected_sources:
                _retain_protected_tests(
                    env, task.new_tests_dir, protected_sources
                )
            else:
                print("Safe mode warning: no deterministic tests available.")
        except Exception as error:
            print(f'Final test selection warning: {error}')

        try:
            _enforce_test_count(
                env,
                task.new_tests_dir,
                min(MAX_SUBMITTED_TESTS, effective_max_tests),
            )

        except Exception as error:
            print(f"Final test-count enforcement warning: {error}")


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