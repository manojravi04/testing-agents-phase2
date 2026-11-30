"""Test-writing agent for unseen Python projects.

The agent's job is to write pytest tests (in tests_new/) that fail on a project with a few injected one-token
bugs and pass on the correct project. Tests that fail on correct code cost points, so the pipeline is built
around one idea: *let the model write many tests, then keep only the ones that provably find a bug*.

Pipeline (details in REPORT.md):

  0. tools/mutants      Mutation analysis. One-token changes (a flipped comparison, a constant +-1 ...) are
                        applied to the code one at a time and the project's own tests are run; the changes that
                        no test notices ("survivors") show where a bug could hide, ranked by how much the
                        change looks like the odd one out among similar lines.
  1. tools/doc_tests    Examples in docstrings, the README and docs/ become tests without any model call.
     tools/doc_defaults Defaults stated in the documentation ("defaults to -1") are compared with the code's
                        own defaults, again without a model call.
  2. tools/container_model  List-, set- and dict-like classes (a sorted list, a cache ...) are probed by
                        running them (which operations work, whether they keep an order, which size
                        constants control their internal blocks); randomized differential tests against
                        a list/set/dict reference model are generated, without a model call.
     cluster stage      For container-like classes that container_model cannot judge completely (caches that
                        evict, classes it could not build) the model writes a randomized differential test
                        against a reference model built from Python builtins.
  3. unit stage         For the functions with the most survivors the model writes small tests whose expected
                        values come from the documentation. Functions with the same shape (lru_cache,
                        lfu_cache, fifo_cache ...) form a family: one conversation, one parametrized test.
  4. tools/oracle_check Every draft is run on the code. An injected bug is a one-token edit, so a failing check
                        that ONE such edit repairs has found a bug; a check that no edit repairs has a wrong
                        expectation. The final files keep only the first kind (checks of the second kind are
                        neutralised), without duplicates, verified in fresh processes.

The model writes drafts into tests_draft/. Only what oracle_check emits reaches tests_new/.
"""

import ast
import base64
import difflib
import io
import json
import keyword
import os
import re
import shlex
import shutil
import time
import tokenize
import uuid
from pathlib import Path

import yaml
from minisweagent.agents.default import DefaultAgent, LimitsExceeded

import sys as _sys

_STUDENT_DIR = str(Path(__file__).resolve().parent)

if _STUDENT_DIR not in _sys.path:
    _sys.path.insert(0, _STUDENT_DIR)

try:   # the strategy planner (strategies/): static analysis -> risk score, techniques, mutation guidance
    from strategies.static_analysis import analyze_source
    from strategies.selector import calculate_risk, select_strategies
    from strategies.mutation_guidance import get_mutation_guidance
except Exception as _error:   # never let the planner stop the agent
    print(f"Strategy planner unavailable: {_error}")
    analyze_source = None


# Limits fixed by the assignment.
MAX_SUBMITTED_TESTS = 300
MAX_SHELL_COMMAND_TIMEOUT_SECONDS = 120
MAX_PROJECT_TOKENS = 400_000

# Token budget. A conversation stops when the project has less than TOKEN_BUDGET_RESERVE tokens left; the
# finishing steps (oracle_check, cleanup) are plain code and cost no tokens.
TOKEN_BUDGET_RESERVE = 10_000
FINAL_RESERVE_TOKENS = 6_000
CLUSTER_SHARE = 0.55            # at most this share of the budget goes to model-based cluster tests
CLUSTER_MAX_TOKENS = 70_000     # per cluster conversation
CLUSTER_MIN_TOKENS = 30_000
CLUSTER_STEP_LIMIT = 9
MAX_CLUSTERS = 3
UNIT_STEP_LIMIT = 8
FALLBACK_STEP_LIMIT = 60
MIN_UNIT_TOKENS = 14_000
MAX_UNIT_TOKENS = 28_000
METHOD_UNITS = True

# Context management: the harness re-sends the whole history on every call, so old tool outputs and old long
# commands are cut (the newest ones stay intact).
COMPACT_CONTEXT = True
KEEP_RECENT_OBSERVATIONS = 3
OLD_OBSERVATION_CHARS = 500
OLD_COMMAND_CHARS = 600
OBSERVATION_CHARS = 5000

# Folders and time budgets.
DRAFTS = "tests_draft"          # raw model output, never submitted
EMIT_SECONDS = 240              # oracle_check emit on one batch of drafts
FINAL_EMIT_SECONDS = 900        # oracle_check emit on all drafts
EMIT_EVERY_UNITS = 6            # drafts are filtered in batches, so a crash later does not lose everything
CONTAINER_EMIT_SECONDS = 420     # oracle_check emit on the (many) tests of tools/container_model
MUTATION_SECONDS = 150          # mutation analysis (a shell command may take 120 s, so it runs in the background)
DOC_TESTS = 150                 # at most this many documentation tests

MAX_UNIT_CHARS = 12000        # longest unit source sent to the model


UNIT_HEADER_CHARS = 3000      # class header (docstring, attributes) kept per part


UNIT_PART_CHARS = 8000        # methods per part when a class is split


MAX_BASE_CHARS = 9000         # in-project base-class source per unit


MAX_DOC_CHARS = 3500          # documentation excerpts per unit


MAX_HINT_LINES = 14           # decision points listed per unit


MAX_UNITS = 40


TEST_EXCERPT_CHARS = 5000     # existing-test excerpts per unit


TEST_HELPER_CHARS = 900       # one helper class or function (e.g. a fake timer)


TEST_CASE_CHARS = 2200        # one existing test or test class


METHOD_SOURCE_CHARS = 7000


METHOD_CLASS_CHARS = 1800


METHOD_CALLEE_CHARS = 1400


METHOD_BASE_CHARS = 2500


METHOD_DOC_CHARS = 2200


METHOD_TEST_CHARS = 3000


METHOD_MAX_UNITS = 36


COMPARE_OPS = {
    ast.Lt: "<", ast.LtE: "<=", ast.Gt: ">", ast.GtE: ">=",
    ast.Eq: "==", ast.NotEq: "!=", ast.Is: "is", ast.IsNot: "is not",
    ast.In: "in", ast.NotIn: "not in",
}


FUNCTION_NODES = (ast.FunctionDef, ast.AsyncFunctionDef)



def _shorten(text, limit):
    """Keep the head and tail of a long string."""
    if not isinstance(text, str) or len(text) <= limit:
        return text

    head = limit * 2 // 3
    tail = limit - head
    omitted = len(text) - head - tail

    return (
        text[:head]
        + f"\n...[{omitted} chars omitted]...\n"
        + (text[-tail:] if tail > 0 else "")
    )


def _shorten_tool_calls(message):
    """Cut long shell commands in an old assistant message."""
    calls = message.get("tool_calls")

    if not isinstance(calls, list) or not calls:
        return message

    changed = False
    new_calls = []

    for call in calls:
        try:
            function = call["function"]
            arguments = json.loads(function["arguments"])
            command = arguments.get("command")

            if isinstance(command, str) and len(command) > OLD_COMMAND_CHARS:
                arguments["command"] = (
                    command[:OLD_COMMAND_CHARS]
                    + "\n# ...[rest of command omitted from history; "
                    "any file it wrote is already on disk]"
                )
                call = {
                    **call,
                    "function": {
                        **function,
                        "arguments": json.dumps(arguments),
                    },
                }
                changed = True

        except Exception:
            pass

        new_calls.append(call)

    return {**message, "tool_calls": new_calls} if changed else message


def _compact_messages(messages):
    """Return a shortened copy of the history for one model call.

    The system message, the task message, and the newest tool outputs (with
    the commands that produced them) stay intact. Older outputs and long
    commands are cut. The full history is kept for the trajectory file.
    """
    if len(messages) <= 2:
        return list(messages)

    tool_indices = [
        index for index, message in enumerate(messages)
        if message.get("role") == "tool"
    ]

    recent = set(tool_indices[-KEEP_RECENT_OBSERVATIONS:])
    recent_commands = {index - 1 for index in recent}

    compacted = []

    for index, message in enumerate(messages):
        role = message.get("role")

        if index < 2:
            compacted.append(message)

        elif (
            role == "tool"
            and index not in recent
            and isinstance(message.get("content"), str)
        ):
            compacted.append({
                **message,
                "content": _shorten(
                    message["content"], OLD_OBSERVATION_CHARS
                ),
            })

        elif role == "assistant" and index not in recent_commands:
            compacted.append(_shorten_tool_calls(message))

        else:
            compacted.append(message)

    return compacted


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


def _node_start(node):
    """First line of a definition, including its decorators."""
    return min(
        [node.lineno]
        + [d.lineno for d in getattr(node, "decorator_list", [])]
    )


def _segment(lines, start, end):
    return "".join(lines[start - 1:end])


def _risk_score(node):
    """Count branches, comparisons and arithmetic in a definition."""
    score = 0

    for child in ast.walk(node):
        if isinstance(child, ast.Compare):
            score += 2
        elif isinstance(child, (ast.If, ast.While, ast.IfExp)):
            score += 1
        elif isinstance(child, (ast.BinOp, ast.AugAssign)):
            score += 1
        elif isinstance(child, ast.BoolOp):
            score += 1

    return score


def _base_names(node):
    names = []

    for base in getattr(node, "bases", []):
        if isinstance(base, ast.Name):
            names.append(base.id)
        elif isinstance(base, ast.Attribute):
            names.append(base.attr)

    return names


def _read_docs(workspace):
    """README and docs/ text, keyed by workspace-relative path."""
    workspace = Path(workspace)
    candidates = sorted(workspace.glob("README*"))
    docs_dir = workspace / "docs"

    if docs_dir.is_dir():
        for pattern in ("*.rst", "*.md", "*.txt"):
            candidates.extend(sorted(docs_dir.rglob(pattern)))

    docs = {}
    total = 0

    for path in candidates:
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue

        total += len(text)

        if total > 600_000:
            break

        docs[path.relative_to(workspace).as_posix()] = text

    return docs


def _doc_excerpts(docs, name, cap=MAX_DOC_CHARS):
    """Windows of documentation around lines that mention `name`."""
    pattern = re.compile(r"\b" + re.escape(name) + r"\b")
    reference = re.compile(
        r"(autoclass|autofunction|autodecorator|class|function|decorator)"
        r"::\s*[\w.]*\b" + re.escape(name) + r"\b"
    )

    chunks = []

    for path, text in docs.items():
        lines = text.splitlines()
        hits = [i for i, line in enumerate(lines) if pattern.search(line)]
        windows = []

        for i in hits:
            low, high = max(0, i - 3), min(len(lines), i + 12)

            if windows and low <= windows[-1][1]:
                windows[-1][1] = max(windows[-1][1], high)
            else:
                windows.append([low, high])

        for low, high in windows:
            body = "\n".join(lines[low:high])
            priority = 0 if reference.search(body) else 1
            chunks.append(
                (priority, f"[{path}:{low + 1}-{high}]\n{body}")
            )

    chunks.sort(key=lambda item: item[0])

    output = ""

    for _, chunk in chunks:
        room = cap - len(output)

        if room < 200:
            break

        output += _shorten(chunk, room) + "\n\n"

    return output.strip() or "(no documentation mentions this name)"


def _merged_doc_excerpts(docs, names):
    """Documentation for several names; a window that mostly repeats an earlier one is left out."""
    seen = {}      # path -> [(first line, last line)] already shown
    parts = []

    for name, cap in names:
        text = _doc_excerpts(docs, name, cap=cap)

        for chunk in re.split(r"\n\n(?=\[[^\]\n]+:\d+-\d+\]\n)", text):
            tag = re.match(r"\[([^\]\n]+):(\d+)-(\d+)\]", chunk)

            if not tag:
                continue

            path, low, high = tag.group(1), int(tag.group(2)), int(tag.group(3))
            length = max(1, high - low + 1)
            shared = sum(max(0, min(high, b) - max(low, a) + 1) for a, b in seen.get(path, []))

            if shared > 0.5 * length:
                continue

            seen.setdefault(path, []).append((low, high))
            parts.append(chunk)

    return "\n\n".join(parts).strip() or "(no documentation mentions this name)"


def _existing_test_excerpts(workspace, name, cap=TEST_EXCERPT_CHARS, prefer=None):
    """How the project's own tests build and use `name` (helpers first)."""
    tests_dir = Path(workspace) / "tests"

    if not tests_dir.is_dir():
        return ""

    pattern = re.compile(r"\b" + re.escape(name) + r"\b")
    helpers = []
    cases = []

    for path in sorted(tests_dir.rglob("*.py")):
        try:
            source = path.read_text(encoding="utf-8", errors="replace")
            tree = ast.parse(source)
        except (OSError, SyntaxError, ValueError):
            continue

        if not pattern.search(source):
            continue

        lines = source.splitlines(keepends=True)
        label = path.relative_to(workspace).as_posix()

        for node in tree.body:
            if not isinstance(
                node,
                (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef),
            ):
                continue

            text = _segment(lines, _node_start(node), node.end_lineno)
            has_tests = any(
                isinstance(member, (ast.FunctionDef, ast.AsyncFunctionDef))
                and member.name.startswith("test")
                for member in ast.walk(node)
            )
            is_test_function = (
                isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
                and node.name.startswith("test")
            )

            if not has_tests and not is_test_function:
                if len(text) <= 2 * TEST_HELPER_CHARS:
                    helpers.append(
                        f"# {label}\n" + _shorten(text, TEST_HELPER_CHARS)
                    )

            elif pattern.search(text):
                cases.append(
                    f"# {label}\n" + _shorten(text, TEST_CASE_CHARS)
                )

    if prefer:
        preferred = re.compile(r"\b" + re.escape(prefer) + r"\b")
        cases.sort(key=lambda chunk: (0 if preferred.search(chunk) else 1, len(chunk)))
    else:
        cases.sort(key=len)
    output = ""

    for chunk in helpers + cases:
        if len(output) + len(chunk) + 2 > cap:
            continue

        output += chunk.rstrip() + "\n\n"

    return output.strip()


def _extract_units(workspace, package):
    """Split the package into public units, riskiest first."""
    workspace = Path(workspace)
    package_dir = workspace / package.replace(".", "/")

    parsed = []
    class_sources = {}
    class_bases = {}

    for path in sorted(package_dir.rglob("*.py")):
        if (
            "__pycache__" in path.parts
            or "tests" in path.parts
            or path.name.startswith("test_")
        ):
            continue

        try:
            source = path.read_text(encoding="utf-8", errors="replace")
            tree = ast.parse(source)
        except (OSError, SyntaxError, ValueError):
            continue

        relative = path.relative_to(workspace).as_posix()
        lines = source.splitlines(keepends=True)
        parsed.append((relative, lines, tree))

        for node in tree.body:
            if isinstance(node, ast.ClassDef):
                class_sources[node.name] = _segment(
                    lines, _node_start(node), node.end_lineno
                )
                class_bases[node.name] = _base_names(node)

    def base_source_for(class_name):
        output = ""
        seen = {class_name}
        queue = list(class_bases.get(class_name, []))

        while queue and len(output) < MAX_BASE_CHARS:
            name = queue.pop(0)

            if name in seen or name not in class_sources:
                continue

            seen.add(name)
            room = MAX_BASE_CHARS - len(output)
            output += _shorten(class_sources[name], room) + "\n\n"
            queue.extend(class_bases.get(name, []))

        return output.strip()

    units = []

    for relative, lines, tree in parsed:
        module = _module_name_for_file(relative, package)

        for node in tree.body:
            if not isinstance(
                node,
                (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef),
            ):
                continue

            if node.name.startswith("_"):
                continue

            start = _node_start(node)
            end = node.end_lineno
            source = _segment(lines, start, end)
            risk = _risk_score(node)
            base = (
                base_source_for(node.name)
                if isinstance(node, ast.ClassDef)
                else ""
            )

            parts = []

            if len(source) <= MAX_UNIT_CHARS or not isinstance(
                node, ast.ClassDef
            ):
                parts.append((_shorten(source, MAX_UNIT_CHARS), start, end))

            else:
                methods = [
                    n for n in node.body
                    if isinstance(
                        n, (ast.FunctionDef, ast.AsyncFunctionDef)
                    )
                ]

                first = (
                    _node_start(methods[0]) if methods else node.end_lineno
                )
                header = _shorten(
                    _segment(lines, start, first - 1), UNIT_HEADER_CHARS
                )

                init = next(
                    (m for m in methods if m.name == "__init__"), None
                )
                init_source = (
                    _segment(lines, _node_start(init), init.end_lineno)
                    if init else ""
                )

                group, size, group_start, group_end = [], 0, None, None

                def flush():
                    if not group:
                        return

                    text = (
                        header
                        + "\n    # ... other methods omitted ...\n"
                        + (init_source + "\n" if init_source else "")
                        + "\n".join(group)
                    )
                    parts.append((text, group_start, group_end))

                for method in methods:
                    if method.name == "__init__":
                        continue

                    text = _segment(
                        lines, _node_start(method), method.end_lineno
                    )

                    if group and size + len(text) > UNIT_PART_CHARS:
                        flush()
                        group, size = [], 0
                        group_start = group_end = None

                    group.append(text)
                    size += len(text)
                    group_start = (
                        _node_start(method)
                        if group_start is None else group_start
                    )
                    group_end = method.end_lineno

                flush()

            for number, (text, part_start, part_end) in enumerate(parts, 1):
                slug = re.sub(r"\W+", "_", node.name).lower()

                if len(parts) > 1:
                    slug += f"_part{number}"

                units.append({
                    "name": node.name,
                    "slug": slug,
                    "file": relative,
                    "module": module,
                    "is_class": isinstance(node, ast.ClassDef),
                    "start": part_start,
                    "end": part_end,
                    "source": text,
                    "base_source": base,
                    "risk": risk,
                })

    units.sort(key=lambda unit: (-unit["risk"], unit["slug"]))

    # Slugs must be unique because they become file names.
    seen = {}

    for unit in units:
        count = seen.get(unit["slug"], 0)
        seen[unit["slug"]] = count + 1

        if count:
            unit["slug"] += f"_{count + 1}"

    return units[:MAX_UNITS]


def _unit_survivors(table, unit):
    """Surviving mutants (changes no existing test notices) in a unit."""
    lines = table.get(unit["file"], {})

    return {
        line: entries
        for line, entries in lines.items()
        if unit["start"] <= line <= unit["end"]
    }


def _parse_package(workspace, package):
    """[(relative path, lines, tree)] for the package's own modules."""
    workspace = Path(workspace)
    package_dir = workspace / package.replace(".", "/")
    parsed = []

    for path in sorted(package_dir.rglob("*.py")):
        if (
            "__pycache__" in path.parts
            or "tests" in path.parts
            or path.name.startswith("test_")
        ):
            continue

        try:
            source = path.read_text(encoding="utf-8", errors="replace")
            tree = ast.parse(source)
        except (OSError, SyntaxError, ValueError):
            continue

        parsed.append(
            (
                path.relative_to(workspace).as_posix(),
                source.splitlines(keepends=True),
                tree,
            )
        )

    return parsed


def _enclosing_definition(tree, line):
    """(class node or None, function node) around a line, or (None, None).

    The function is the outermost one at module level or directly in a
    top-level class; a nested class counts as the function.
    """
    for node in tree.body:
        if not (_node_start(node) <= line <= node.end_lineno):
            continue

        if isinstance(node, FUNCTION_NODES):
            return None, node

        if isinstance(node, ast.ClassDef):
            for member in node.body:
                if isinstance(member, FUNCTION_NODES + (ast.ClassDef,)) and (
                    _node_start(member) <= line <= member.end_lineno
                ):
                    return node, member

            return node, None

    return None, None


def _path_conditions(function_node, line, limit=3):
    """Conditions of the `if`/`while` statements that guard a line."""
    found = []

    def covers(statements):
        return any(
            getattr(item, "lineno", 0) <= line <= getattr(item, "end_lineno", 0)
            for item in statements
        )

    def visit(node):
        for child in ast.iter_child_nodes(node):
            low = getattr(child, "lineno", None)
            high = getattr(child, "end_lineno", None)

            if low is None or not (low <= line <= high):
                continue

            if isinstance(child, (ast.If, ast.While)) and child.lineno != line:
                try:
                    text = ast.unparse(child.test)
                except Exception:
                    text = ""

                if text:
                    if covers(child.body):
                        found.append(text)
                    elif isinstance(child, ast.If) and covers(child.orelse):
                        found.append(f"not ({text})")

            visit(child)

    visit(function_node)
    return [text[:90] for text in found[-limit:]]


def _compare_index(parsed):
    """{(left, right): [(file, line, operator, code)]} for simple comparisons."""
    index = {}

    for relative, lines, tree in parsed:
        for node in ast.walk(tree):
            if not isinstance(node, ast.Compare) or len(node.ops) != 1:
                continue

            operator = COMPARE_OPS.get(type(node.ops[0]))

            if operator is None:
                continue

            try:
                key = (ast.unparse(node.left), ast.unparse(node.comparators[0]))
            except Exception:
                continue

            code = lines[node.lineno - 1].strip() if node.lineno <= len(lines) else ""
            index.setdefault(key, []).append(
                (relative, node.lineno, operator, code)
            )

    return index


def _survivor_notes(relative, lines, function_node, entries_by_line, compares):
    """Facts about each undetected change that help the model pick a side."""
    notes = {}

    for line, entries in entries_by_line.items():
        facts = []
        conditions = _path_conditions(function_node, line)

        if conditions:
            facts.append("reached only when: " + "; and ".join(conditions))

        code = lines[line - 1] if 0 < line <= len(lines) else ""
        numbers = re.findall(r"(?<![\w.])\d+(?![\w.])", code)

        for entry in entries:
            change = str(entry.get("change", ""))
            parts = change.split(" -> ")

            if len(parts) != 2:
                continue

            before, after = parts[0].strip(), parts[1].strip()

            if before.isdigit() and after.isdigit():
                if after in numbers and before in numbers and before != after:
                    low, high = sorted((before, after), key=int)
                    facts.append(
                        f"the same line contains both {low} and {high}; "
                        "if they are meant to be equal, this line is wrong"
                    )

            if before in COMPARE_OPS.values() and after in COMPARE_OPS.values():
                for node in ast.walk(function_node):
                    if (
                        isinstance(node, ast.Compare)
                        and node.lineno == line
                        and len(node.ops) == 1
                        and COMPARE_OPS.get(type(node.ops[0])) == before
                    ):
                        try:
                            key = (
                                ast.unparse(node.left),
                                ast.unparse(node.comparators[0]),
                            )
                        except Exception:
                            continue

                        for other in compares.get(key, []):
                            if other[2] == after and not (
                                other[0] == relative and other[1] == line
                            ):
                                facts.append(
                                    f"the same operands are compared with "
                                    f"`{after}` at {other[0]} line {other[1]}: "
                                    f"`{other[3][:90]}`; the odd one out is "
                                    "usually the bug"
                                )
                                break

        unique = list(dict.fromkeys(facts))

        if unique:
            notes[line] = unique[:3]

    return notes


def _extract_method_units(workspace, package, table):
    """One unit per function or method that has undetected changes."""
    parsed = _parse_package(workspace, package)

    if not parsed:
        return []

    class_sources, class_bases = {}, {}

    for relative, lines, tree in parsed:
        for node in tree.body:
            if isinstance(node, ast.ClassDef):
                class_sources[node.name] = _segment(
                    lines, _node_start(node), node.end_lineno
                )
                class_bases[node.name] = _base_names(node)

    def base_source_for(class_name):
        output, seen = "", {class_name}
        queue = list(class_bases.get(class_name, []))

        while queue and len(output) < METHOD_BASE_CHARS:
            name = queue.pop(0)

            if name in seen or name not in class_sources:
                continue

            seen.add(name)
            output += _shorten(
                class_sources[name], METHOD_BASE_CHARS - len(output)
            ) + "\n\n"
            queue.extend(class_bases.get(name, []))

        return output.strip()

    compares = _compare_index(parsed)
    units = []

    for relative, lines, tree in parsed:
        per_file = table.get(relative, {})
        groups = {}

        for line, entries in per_file.items():
            class_node, function_node = _enclosing_definition(tree, line)

            if function_node is None:
                continue

            key = (
                class_node.name if class_node else "",
                function_node.name,
                _node_start(function_node),
            )
            groups.setdefault(key, (class_node, function_node, {}))[2][line] = entries

        module = _module_name_for_file(relative, package)

        for (class_name, function_name, _), (
            class_node, function_node, entries_by_line
        ) in groups.items():
            start = _node_start(function_node)
            end = function_node.end_lineno
            survivors = sorted(entries_by_line)
            text = _segment(lines, start, end)

            if len(text) > METHOD_SOURCE_CHARS:
                body_start = (
                    function_node.body[0].lineno
                    if getattr(function_node, "body", None) else start
                )
                low = max(body_start, survivors[0] - 35)
                high = min(end, survivors[-1] + 35)
                text = (
                    _segment(lines, start, body_start - 1)
                    + "    # ... (part of the function omitted) ...\n"
                    + _segment(lines, low, high)
                )
                text = _shorten(text, METHOD_SOURCE_CHARS)

            context = ""

            if class_node is not None:
                methods = [
                    m for m in class_node.body if isinstance(m, FUNCTION_NODES)
                ]
                first = (
                    _node_start(methods[0]) if methods else class_node.end_lineno
                )
                context = _shorten(
                    _segment(lines, _node_start(class_node), first - 1),
                    METHOD_CLASS_CHARS,
                )
                init = next((m for m in methods if m.name == "__init__"), None)

                if init is not None and init is not function_node:
                    context += "\n" + _shorten(
                        _segment(lines, _node_start(init), init.end_lineno),
                        METHOD_CLASS_CHARS,
                    )

                called = []

                for name in re.findall(r"self\.(\w+)\(", text):
                    if name not in called:
                        called.append(name)

                for name in called[:3]:
                    callee = next((m for m in methods if m.name == name), None)

                    if callee is None or callee is function_node or callee is init:
                        continue

                    context += "\n" + _shorten(
                        _segment(lines, _node_start(callee), callee.end_lineno),
                        METHOD_CALLEE_CHARS,
                    )

            display = f"{class_name}.{function_name}" if class_name else function_name
            pattern = class_name or function_name
            importable = class_name or function_name
            import_line = f"from {module} import {importable}" if module else ""

            units.append({
                "name": display,
                "pattern": pattern,
                "method": function_name,
                "slug": re.sub(r"\W+", "_", display).strip("_").lower(),
                "file": relative,
                "module": module,
                "is_class": bool(class_name),
                "start": start,
                "end": end,
                "source": (context + "\n\n" + text).strip(),
                "text": text,
                "base_source": base_source_for(class_name) if class_name else "",
                "risk": _risk_score(function_node),
                "import_line": import_line,
                "notes": _survivor_notes(
                    relative, lines, function_node, entries_by_line, compares
                ),
            })

    for unit in units:
        unit["survivors"] = len(_unit_survivors(table, unit))

    units.sort(
        key=lambda unit: (-unit["survivors"], -unit["risk"], unit["slug"])
    )
    seen = {}

    for unit in units:
        count = seen.get(unit["slug"], 0)
        seen[unit["slug"]] = count + 1

        if count:
            unit["slug"] += f"_{count + 1}"

    return units[:METHOD_MAX_UNITS]


def _ignore_missing_cost(model):
    """OpenRouter sometimes reports cost 0; mini-swe-agent then raises and the
    call is lost. Our budget counts tokens, so ignore cost errors."""
    seen = set()
    queue = [model]

    while queue:
        obj = queue.pop()

        if obj is None or id(obj) in seen:
            continue

        seen.add(id(obj))
        config = getattr(obj, "config", None)

        if config is not None and hasattr(config, "cost_tracking"):
            try:
                config.cost_tracking = "ignore_errors"
            except Exception:
                try:
                    object.__setattr__(config, "cost_tracking", "ignore_errors")
                except Exception:
                    pass

        for name in ("_model", "model"):
            queue.append(getattr(obj, name, None))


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



# ---------------------------------------------------------------------------------------------------------
# Running tools
# ---------------------------------------------------------------------------------------------------------

def _tool(name):
    """Path of one of the tools that ship with the agent."""
    return Path(__file__).resolve().parent / "tools" / name


def _ensure_tools_executable():
    """The model calls the tools by name through PATH, so they must be executable (a copy may lose the bit)."""
    folder = Path(__file__).resolve().parent / "tools"

    try:
        for path in folder.iterdir():
            if path.is_file() and not os.access(path, os.X_OK):
                path.chmod(path.stat().st_mode | 0o111)
    except OSError:
        pass


def _sh(env, command):
    """Run one shell command through the environment and return its output."""
    result = env.execute({"command": command})
    return result.get("output", "") if isinstance(result, dict) else str(result)


def _json_in(text):
    """The JSON object inside a command's output."""
    first, last = text.find("{"), text.rfind("}")

    if first < 0 or last < first:
        raise ValueError("no JSON in output: " + text[-300:])

    return json.loads(text[first:last + 1])


_SPAWN = (
    "import subprocess, sys; "
    "subprocess.Popen(['sh', '-c', sys.argv[1]], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, "
    "stderr=subprocess.DEVNULL, start_new_session=True)"
)


def _run_detached(env, command, seconds):
    """Run a command that may take minutes (one shell command is limited to 120 s) in the background and wait.

    Returns (finished, output). A command that is still running after `seconds` is killed with all its children.
    """
    token = uuid.uuid4().hex[:8]
    log, done, pid = f".bg_{token}.log", f".bg_{token}.done", f".bg_{token}.pid"
    inner = f"echo $$ > {pid}; ({command}) > {log} 2>&1; echo $? > {done}"
    _sh(env, "python -c " + shlex.quote(_SPAWN) + " " + shlex.quote(inner))

    wait = (
        f"for i in $(seq 1 90); do [ -f {done} ] && break; sleep 1; done; "
        f"[ -f {done} ] && echo __FINISHED__"
    )
    deadline = time.time() + seconds
    finished = False

    while time.time() < deadline:
        if "__FINISHED__" in _sh(env, wait):
            finished = True
            break

    if not finished:
        kill = f"import os, signal; os.killpg(int(open('{pid}').read()), signal.SIGKILL)"
        _sh(env, "python -c " + shlex.quote(kill) + " 2>/dev/null; true")

    output = _sh(env, f"cat {log} 2>/dev/null")
    _sh(env, f"rm -f {log} {done} {pid}")
    return finished, output


def _mutation_analysis(env, package):
    """Survivors of the one-token mutants: changes that the project's own tests do not notice."""
    command = (
        f"python {shlex.quote(str(_tool('mutants')))} --target {shlex.quote(package)} "
        f"--time {MUTATION_SECONDS} --top 400 --json"
    )

    try:
        _, output = _run_detached(env, command, MUTATION_SECONDS + 150)
        data = _json_in(output)

        if not isinstance(data.get("functions"), list):
            raise ValueError("unexpected format")

    except Exception as error:
        print(f"Mutation analysis unavailable; continuing without it: {error}")
        return {}

    print(
        f"Mutation analysis: {data.get('survived', 0)} survivors, "
        f"{data.get('killed', 0)} killed, {data.get('not_run_by_tests', 0)} not run by any test."
    )
    return data


def _survivors_table(mutation_data):
    """{file: {line: [survivor, ...]}}; every survivor also knows the function it is in."""
    table = {}

    for function in (mutation_data or {}).get("functions", []):
        file = Path(function.get("file", "")).as_posix()

        for survivor in function.get("survived", []):
            line = survivor.get("line")

            if isinstance(line, int):
                table.setdefault(file, {}).setdefault(line, []).append(
                    {**survivor, "function": function.get("function", "")}
                )

    return table


# ---------------------------------------------------------------------------------------------------------
# Hints: the lines the existing tests miss, most suspicious first
# ---------------------------------------------------------------------------------------------------------

def _survivor_rows(table, spans, executed=()):
    """One row per line with changes the existing tests miss, inside the given (file, first, last) spans.

    Lines that no other draft has run yet come first, then the lines whose neighbours look most different
    ("odd one out"): the bugs are single changed tokens, so a buggy line usually disagrees with its siblings.
    """
    rows = {}

    for file, start, end in spans:
        for line, entries in table.get(file, {}).items():
            if not start <= line <= end:
                continue

            best = max(entries, key=lambda entry: entry.get("plaus") or 0.0)
            rows[(file, line)] = {
                "file": file,
                "line": line,
                "code": str(best.get("code", "")).strip(),
                "changes": sorted({str(entry.get("change", "?")) for entry in entries}),
                "plaus": max(entry.get("plaus") or 0.0 for entry in entries),
                "odd": best.get("odd") or "",
                "uncovered": any(entry.get("status") == "uncovered" for entry in entries),
                "function": best.get("function", ""),
                "executed": f"{file}:{line}" in executed,
            }

    return sorted(
        rows.values(),
        key=lambda row: (row["executed"], -row["plaus"], row["file"], row["line"]),
    )


def _format_hints(rows, notes=None, limit=MAX_HINT_LINES, show_file=False, cap=3500):
    """The rows as text for a prompt."""
    if not rows:
        return (
            "(the mutation tool found nothing that the existing tests miss here: "
            "only add a few tests for documented behaviour)"
        )

    blocks = []

    for row in rows[:limit]:
        where = f"{row['file']}:{row['line']}" if show_file else f"line {row['line']}"
        text = (
            f"- {where}: `{row['code']}`\n"
            f"  The existing tests cannot tell this apart from the variant where: {'; '.join(row['changes'])}"
        )

        if row["uncovered"]:
            text += "  (no existing test even runs this line)"

        if row["odd"]:
            text += f"\n  Note: {row['odd']}"

        for fact in (notes or {}).get(row["line"], []):
            text += f"\n  Note: {fact}"

        blocks.append(text)

    return "\n".join(blocks)[:cap]


def _write_targets(task, rows):
    """Tell oracle_check which lines this conversation is about; it reports the ones the tests never run."""
    payload = [
        {"file": row["file"], "line": row["line"], "code": row["code"], "function": row["function"]}
        for row in rows[:60]
    ]

    try:
        (Path(task.workspace) / ".oracle_targets.json").write_text(json.dumps(payload))
    except OSError:
        pass


# ---------------------------------------------------------------------------------------------------------
# Clusters: container-like classes get a model-based test
# ---------------------------------------------------------------------------------------------------------

CONTAINER_METHODS = {"__len__", "__iter__", "__contains__", "__getitem__", "__setitem__", "__delitem__"}
CONTAINER_BASES = {
    "MutableMapping", "Mapping", "MutableSequence", "Sequence", "MutableSet", "Set", "dict", "list", "set",
    "frozenset", "tuple", "OrderedDict", "UserDict", "UserList", "defaultdict", "deque", "Counter",
    "KeysView", "ItemsView", "ValuesView", "MappingView", "Collection", "Container", "Iterable", "Sized",
}
SKIPPED_DUNDERS = {
    "__repr__", "__str__", "__reduce__", "__reduce_ex__", "__getstate__", "__setstate__", "__class_getitem__",
    "__init_subclass__", "__del__", "__hash__", "__sizeof__", "__dir__", "__format__", "__new__",
}
OUTLINE_CHARS = 9000
CLUSTER_HINT_LINES = 24
CLUSTER_MIN_SURVIVORS = 3


def _doc_line(node, limit=110, lines=1):
    """First line(s) of a docstring."""
    text = ast.get_docstring(node) or ""
    parts = [part.strip() for part in text.splitlines() if part.strip()][:lines]
    return " ".join(parts)[:limit * lines]


def _public_methods(class_node):
    """Methods worth testing through the public API (public names, __init__ and the data-model dunders)."""
    found = []

    for item in class_node.body:
        if not isinstance(item, FUNCTION_NODES):
            continue

        name = item.name

        if name.startswith("__") and name.endswith("__"):
            if name in SKIPPED_DUNDERS:
                continue
        elif name.startswith("_"):
            continue

        found.append(item)

    return found


def _find_clusters(workspace, package, table):
    """Families of container-like classes, most promising first.

    A family is an in-project base class with its subclasses (a cache and its LRU/LFU/TTL variants). Small
    families defined in the same file are merged into the biggest one (a mapping and its view classes). A family
    needs a few survivors, otherwise the existing tests already cover it.
    """
    parsed = _parse_package(workspace, package)
    classes = {}

    for relative, lines, tree in parsed:
        for node in tree.body:
            if isinstance(node, ast.ClassDef):
                classes[node.name] = {
                    "node": node,
                    "file": relative,
                    "module": _module_name_for_file(relative, package),
                    "bases": _base_names(node),
                }

    def chain(name):
        """The class and its in-project ancestors."""
        found, queue = [], [name]

        while queue:
            current = queue.pop(0)

            if current in found or current not in classes:
                continue

            found.append(current)
            queue.extend(classes[current]["bases"])

        return found

    def container_like(name):
        methods, bases = set(), set()

        for ancestor in chain(name):
            methods |= {
                item.name for item in classes[ancestor]["node"].body if isinstance(item, FUNCTION_NODES)
            }
            bases |= set(classes[ancestor]["bases"])

        return len(methods & CONTAINER_METHODS) >= 2 or bool(bases & CONTAINER_BASES)

    def root(name):
        seen = {name}

        while True:
            parents = [base for base in classes[name]["bases"] if base in classes and base not in seen]

            if not parents:
                return name

            name = parents[0]
            seen.add(name)

    families = {}

    for name in classes:
        if container_like(name):
            families.setdefault(root(name), []).append(name)

    by_file = {}

    for head, members in families.items():
        by_file.setdefault(classes[head]["file"], []).append((head, members))

    clusters = []

    for file, group in by_file.items():
        group.sort(key=lambda item: -sum(len(_public_methods(classes[n]["node"])) for n in item[1]))
        host_head, host_members = group[0]
        merged = list(host_members)

        for head, members in group[1:]:
            size = sum(len(_public_methods(classes[n]["node"])) for n in members)

            if len(members) <= 3 and size <= 25:
                merged.extend(members)
            else:
                clusters.append((head, members))

        clusters.append((host_head, merged))

    result = []

    for head, members in clusters:
        public = [name for name in members if not name.startswith("_")]
        methods = sum(len(_public_methods(classes[name]["node"])) for name in members)

        if not public or methods < 4:
            continue

        # Base classes first, then the rest in file order.
        members.sort(key=lambda name: (len(chain(name)), classes[name]["node"].lineno))
        spans = [
            (classes[name]["file"], _node_start(classes[name]["node"]), classes[name]["node"].end_lineno)
            for name in members
        ]
        survivors = sum(len(_survivor_rows(table, [span])) for span in spans)

        if survivors < CLUSTER_MIN_SURVIVORS:
            continue

        main = head if head in public else public[0]
        result.append({
            "name": main,
            "slug": re.sub(r"\W+", "_", main).strip("_").lower(),
            "classes": members,
            "public": public,
            "spans": spans,
            "survivors": survivors,
            "methods": methods,
            "info": {name: classes[name] for name in members},
        })

    result.sort(key=lambda cluster: (-cluster["survivors"], -cluster["methods"], cluster["slug"]))
    seen = {}

    for cluster in result:
        count = seen.get(cluster["slug"], 0)
        seen[cluster["slug"]] = count + 1

        if count:
            cluster["slug"] += f"_{count + 1}"

    return result[:MAX_CLUSTERS]


def _cluster_outline(cluster):
    """The public API of the family: signatures with the first line of each docstring."""
    chunks = []

    for name in cluster["classes"]:
        node = cluster["info"][name]["node"]
        bases = ", ".join(ast.unparse(base) for base in node.bases)
        lines = [f"class {name}({bases}):"]
        doc = _doc_line(node, limit=160, lines=2)

        if doc:
            lines.append(f'    """{doc}"""')

        if name.startswith("_"):
            lines.append("    # (internal base class: use it through the public classes)")

        for item in _public_methods(node):
            signature = f"def {item.name}({ast.unparse(item.args)})"
            for decorator in item.decorator_list:
                text = ast.unparse(decorator)

                if text in ("property", "staticmethod", "classmethod"):
                    lines.append(f"    @{text}")

            doc = _doc_line(item, limit=120, lines=3 if item.name == "__init__" else 1)
            lines.append(f"    {signature[:140]}" + (f"  # {doc}" if doc else ""))

        chunks.append("\n".join(lines))

    return _shorten("\n\n".join(chunks), OUTLINE_CHARS)


def _import_lines(cluster):
    by_module = {}

    for name in cluster["public"]:
        module = cluster["info"][name]["module"]

        if module:
            by_module.setdefault(module, []).append(name)

    return "\n".join(
        f"from {module} import {', '.join(sorted(names))}" for module, names in sorted(by_module.items())
    )


# ---------------------------------------------------------------------------------------------------------
# One conversation with a token cap
# ---------------------------------------------------------------------------------------------------------

class BudgetedAgent(DefaultAgent):
    """DefaultAgent with a token cap per conversation, a shortened history and the shell time limit."""

    def __init__(self, *args, token_cap=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.token_cap = token_cap
        self.start_total = getattr(self.model, "total_tokens", 0)
        self.nudged = False

    def query(self):
        total = getattr(self.model, "total_tokens", None)
        left = getattr(self.model, "tokens_left", None)

        if left is not None and left < TOKEN_BUDGET_RESERVE:
            raise _token_limit_exit()

        if self.token_cap and total is not None:
            used = total - self.start_total

            if used >= self.token_cap:
                raise _token_limit_exit()

            if not self.nudged and used >= 0.7 * self.token_cap:
                self.nudged = True
                self.add_messages(
                    self.model.format_message(
                        role="user",
                        content=(
                            "Budget notice: most of your budget for this task is used. Make your last "
                            "improvement now (rewrite the whole file, then run oracle_check on it once more), "
                            "then run `echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT` as a separate command."
                        ),
                    )
                )

        return self._query_model()

    def _query_model(self):
        """Query the model on a shortened view of the history."""
        if not COMPACT_CONTEXT:
            return super().query()

        full_history = self.messages
        self.messages = _compact_messages(full_history)

        try:
            # DefaultAgent.query appends the reply to the shortened list.
            message = super().query()
        finally:
            self.messages = full_history

        full_history.append(message)
        return message

    def execute_actions(self, message):
        """Execute the model's commands with the assignment's shell time limit."""
        actions = message.get("extra", {}).get("actions", [])
        outputs = [self.env.execute(_apply_shell_timeout(action)) for action in actions]

        for output in outputs:
            if isinstance(output, dict) and isinstance(output.get("output"), str):
                output["output"] = _shorten(output["output"], OBSERVATION_CHARS)

        return self.add_messages(
            *self.model.format_observation_messages(message, outputs, self.get_template_vars())
        )


def _load_prompts(task, name):
    return yaml.safe_load((Path(task.student_dir) / "prompts" / f"{name}.yaml").read_text())


def _conversation(task, model, env, prompts, slug, cap, steps, variables):
    """Run one conversation; returns True if it ended normally (a failed one just ends early)."""
    agent = BudgetedAgent(
        model,
        env,
        token_cap=cap,
        system_template=prompts["system_template"],
        instance_template=prompts["instance_template"],
        step_limit=steps,
        cost_limit=0,
        output_path=Path(task.trajectory_path).with_name(f"trajectory_{slug}.json"),
    )

    try:
        agent.run(
            project=task.project,
            summary=task.summary,
            package=task.package,
            new_tests_dir=DRAFTS,
            unit_steps=steps,
            **variables,
        )
        return True

    except Exception as error:
        print(f"Conversation {slug} ended with an error: {error}")
        return False


# ---------------------------------------------------------------------------------------------------------
# Drafts and filtering
# ---------------------------------------------------------------------------------------------------------

class _Progress:
    """What the stages have done so far."""

    def __init__(self):
        self.executed = set()      # "file:line" the drafts run
        self.pending = []          # draft files not yet filtered
        self.all_drafts = []       # every draft written, in order
        self.container_classes = {}  # class name -> ordering ("sorted", "insertion", "unordered") of what container_model tested


def _draft_names(task):
    directory = Path(task.workspace) / DRAFTS
    return sorted(path.name for path in directory.glob("test_*.py")) if directory.is_dir() else []


def _listing(task):
    """{file name: (mtime, size)} of the submitted test folder."""
    directory = Path(task.workspace) / task.new_tests_dir
    found = {}

    if directory.is_dir():
        for path in directory.glob("test_*.py"):
            stat = path.stat()
            found[path.name] = (stat.st_mtime_ns, stat.st_size)

    return found


def _adopt_strays(task, before):
    """A model that writes into the submitted folder anyway: move its files to the drafts, unfiltered."""
    workspace = Path(task.workspace)
    drafts = workspace / DRAFTS
    drafts.mkdir(exist_ok=True)

    for name, stamp in _listing(task).items():
        if before.get(name) == stamp:
            continue

        source = workspace / task.new_tests_dir / name
        target = drafts / name
        number = 1

        while target.exists():
            number += 1
            target = drafts / f"{Path(name).stem}_{number}.py"

        source.replace(target)
        print(f"Moved {name} from {task.new_tests_dir}/ to {DRAFTS}/ (only filtered tests may be submitted).")


def _emit(env, task, names, seconds):
    """Filter draft files with oracle_check; the surviving tests are written to the submitted folder."""
    names = [name for name in names if (Path(task.workspace) / DRAFTS / name).is_file()]

    if not names:
        return True

    paths = " ".join(shlex.quote(f"{DRAFTS}/{name}") for name in names)
    command = (
        f"python {shlex.quote(str(_tool('oracle_check')))} emit {paths} "
        f"--time {int(seconds)} --out {shlex.quote(task.new_tests_dir)}"
    )

    try:
        finished, output = _run_detached(env, command, int(seconds * 2.2) + 150)
    except Exception as error:
        print(f"Filtering failed: {error}")
        return False

    summary = "\n".join(output.strip().splitlines()[:14])
    print(f"oracle_check emit on {len(names)} draft file(s): {'done' if finished else 'DID NOT FINISH'}\n{summary}")

    for match in re.finditer(r"^\s*BUG\s+(\S+?):(\d+)\s", output, re.MULTILINE):
        FOUND_LINES.add((match.group(1), int(match.group(2))))

    return finished


FOUND_LINES = set()   # (file, line) of the likely bugs that kept tests already find


def _forget_found(table):
    """Remove lines whose bug a kept test already finds, so the model spends no tokens on them."""
    removed = 0

    for file, line in list(FOUND_LINES):
        if line in table.get(file, {}):
            del table[file][line]
            removed += 1

    if removed:
        print(f"Already found by kept tests: {removed} line(s) taken off the list for the model.")


def _flush(env, task, progress, seconds=EMIT_SECONDS):
    """Filter the drafts written since the last time."""
    if progress.pending:
        names, progress.pending = progress.pending, []
        _emit(env, task, names, seconds)


def _executed_lines(env, task, progress):
    """Package lines that the drafts run (so the next conversations can aim at the rest)."""
    names = _draft_names(task)

    if not names:
        return

    paths = " ".join(shlex.quote(f"{DRAFTS}/{name}") for name in names)
    output_file = ".oracle_cover.json"
    command = f"python {shlex.quote(str(_tool('oracle_check')))} cover {paths} --time 90 --json {output_file}"

    try:
        _run_detached(env, command, 240)
        data = json.loads((Path(task.workspace) / output_file).read_text())
        progress.executed = set(data.get("executed", []))
        print(f"Coverage of the drafts: {len(progress.executed)} package lines.")

    except Exception as error:
        print(f"Coverage of the drafts unavailable: {error}")


def _unsafe_reason(source):
    """Why the grader would throw away this whole test file (it must not read the code under test)."""
    forbidden_modules = {
        "inspect", "os", "io", "pathlib", "importlib", "linecache", "dis", "subprocess", "shutil", "glob",
        "marshal", "ast", "tokenize", "pkgutil", "runpy", "sys", "gc", "ctypes", "mmap",
    }
    forbidden_names = {"open", "exec", "eval", "compile", "globals", "vars", "__import__", "breakpoint"}
    forbidden_attributes = {
        "__code__", "__file__", "__globals__", "__loader__", "__spec__", "__path__", "modules", "getsource",
        "getsourcelines", "read_text", "read_bytes", "co_code", "f_code",
    }

    try:
        tree = ast.parse(source)
    except (SyntaxError, ValueError) as error:
        return f"does not parse: {error}"

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names = {alias.name.split(".")[0] for alias in node.names}
        elif isinstance(node, ast.ImportFrom):
            names = {(node.module or "").split(".")[0]}
        else:
            names = set()

        if names & forbidden_modules:
            return f"imports {sorted(names & forbidden_modules)[0]}"

        if isinstance(node, ast.Name) and node.id in forbidden_names:
            return f"uses {node.id}"

        if isinstance(node, ast.Attribute) and node.attr in forbidden_attributes:
            return f"uses .{node.attr}"

    return ""


def _clean_submission(task):
    """Only test_*.py files that the grader accepts stay in the submitted folder."""
    directory = Path(task.workspace) / task.new_tests_dir

    if not directory.is_dir():
        return

    for path in sorted(directory.iterdir()):
        try:
            if path.is_dir() and not path.is_symlink():
                shutil.rmtree(path, ignore_errors=True)
                continue

            reason = ""

            if path.is_symlink() or not (path.name.startswith("test_") and path.suffix == ".py"):
                reason = "not a plain test_*.py file"
            else:
                reason = _unsafe_reason(path.read_text(encoding="utf-8", errors="replace"))

            if reason:
                path.unlink()
                print(f"Removed {path.name} from the submission: {reason}.")

        except OSError as error:
            print(f"Could not check {path.name}: {error}")


# ---------------------------------------------------------------------------------------------------------
# Stages
# ---------------------------------------------------------------------------------------------------------

def _docs_stage(env, task, progress):
    """Examples and stated defaults in the documentation become tests; no model call."""
    steps = [
        ("Documentation tests", f"python {shlex.quote(str(_tool('doc_tests')))} --out {DRAFTS} --max-tests {DOC_TESTS}",
         "test_docs_"),
        ("Documented defaults", f"python {shlex.quote(str(_tool('doc_defaults')))} --out {DRAFTS}", "test_defaults"),
        ("Call forms", f"python {shlex.quote(str(_tool('call_forms')))} --out {DRAFTS}", "test_forms_"),
    ]

    for label, command, prefix in steps:
        try:
            output = _sh(env, command)
        except Exception as error:
            print(f"{label}: failed: {error}")
            continue

        print(f"{label}:", " | ".join(line.strip() for line in output.strip().splitlines()[:2]))
        names = [name for name in _draft_names(task) if name.startswith(prefix) and name not in progress.all_drafts]
        progress.all_drafts.extend(names)
        progress.pending.extend(names)

    _flush(env, task, progress)


def _container_stage(env, task, progress):
    """Model-free differential tests for list-, set- and dict-like classes (tools/container_model)."""
    report = ".container_model.json"
    command = f"python {shlex.quote(str(_tool('container_model')))} --out {DRAFTS} --json {report}"

    try:
        output = _sh(env, command)
    except Exception as error:
        print(f"Container tests: failed: {error}")
        return

    lines = [line.strip() for line in output.strip().splitlines() if line.strip()]
    print("Container tests:", " | ".join(lines[-1:]))

    try:
        data = json.loads((Path(task.workspace) / report).read_text())
    except (OSError, ValueError):
        return

    names = []

    for item in data.get("classes", []):
        progress.container_classes[item["name"]] = item["order"]

        if item["file"] not in progress.all_drafts:
            names.append(item["file"])

    progress.all_drafts.extend(names)
    progress.pending.extend(names)
    _flush(env, task, progress, seconds=CONTAINER_EMIT_SECONDS)

    if names:
        _guard("Coverage of the container tests", _executed_lines, env, task, progress)


def _covered_by_container_tests(cluster, progress):
    """True when container_model tested the family's main class and most of its methods (fixed, known order).

    Helper classes it cannot build on its own (views over a mapping, say) do not count against the family."""
    if progress.container_classes.get(cluster["name"]) not in ("sorted", "insertion"):
        return False

    total = covered = 0

    for name in cluster["classes"]:
        count = len(_public_methods(cluster["info"][name]["node"]))
        total += count

        if progress.container_classes.get(name) in ("sorted", "insertion"):
            covered += count

    return total > 0 and covered >= 0.7 * total


def _tokens_left(model):
    left = getattr(model, "tokens_left", None)
    return MAX_PROJECT_TOKENS if left is None else left


def _cluster_stage(task, model, env, table, docs, progress):
    """Model-based tests for container-like classes. Returns the number of conversations run."""
    clusters = _find_clusters(task.workspace, task.package, table)
    covered = [cluster for cluster in clusters if _covered_by_container_tests(cluster, progress)]

    for cluster in covered:
        print(f"Cluster stage: {cluster['name']} is already tested exhaustively by container_model; skipped.")

    clusters = [cluster for cluster in clusters if cluster not in covered]

    if not clusters:
        print("Cluster stage: no container-like class family with survivors.")
        return 0

    prompts = _load_prompts(task, "cluster")
    stage_budget = int(_tokens_left(model) * CLUSTER_SHARE)
    spent = 0
    ran = 0
    print(
        "Cluster stage: "
        + "; ".join(f"{c['name']} ({len(c['classes'])} classes, {c['survivors']} survivors)" for c in clusters)
    )

    for round_number in (1, 2):
        if round_number == 2:
            # A second pass for the family that still has the most lines no draft has run.
            _executed_lines(env, task, progress)
            open_counts = [
                (len([row for row in _survivor_rows(table, c["spans"], progress.executed) if not row["executed"]]), c)
                for c in clusters
            ]
            open_counts.sort(key=lambda item: -item[0])
            todo = [c for count, c in open_counts[:1] if count >= 6]
        else:
            todo = clusters

        for index, cluster in enumerate(todo):
            remaining = len(todo) - index
            cap = min(CLUSTER_MAX_TOKENS, (stage_budget - spent) // max(1, remaining))
            usable = _tokens_left(model) - FINAL_RESERVE_TOKENS

            if cap < CLUSTER_MIN_TOKENS or usable < CLUSTER_MIN_TOKENS:
                print("Cluster stage: token budget used up.")
                return ran

            slug = cluster["slug"] + ("_p2" if round_number == 2 else "")
            rows = _survivor_rows(table, cluster["spans"], progress.executed if round_number == 2 else ())
            _write_targets(task, rows)
            file_slug = f"{slug}"
            first = cluster["classes"][0]
            main_docs = _doc_excerpts(docs, cluster["name"], cap=4500)

            for other in cluster["public"][:4]:
                if other != cluster["name"]:
                    main_docs += "\n" + _doc_excerpts(docs, other, cap=1200)

            variables = {
                "cluster_name": ", ".join(cluster["public"])[:100],
                "cluster_slug": file_slug,
                "hints": _format_hints(rows, limit=CLUSTER_HINT_LINES, show_file=True, cap=6500),
                "docs": main_docs.strip()[:7000],
                "existing_tests": _existing_test_excerpts(task.workspace, cluster["name"], cap=4000)
                or _existing_test_excerpts(task.workspace, first, cap=4000),
                "import_lines": _import_lines(cluster),
                "outline": _cluster_outline(cluster),
            }

            before_drafts = set(_draft_names(task))
            before_submitted = _listing(task)
            start = getattr(model, "total_tokens", 0)
            print(f"Cluster {slug}: cap {cap:,} tokens, {len(rows)} survivor lines.")
            _conversation(task, model, env, prompts, f"cluster_{slug}", cap, CLUSTER_STEP_LIMIT, variables)
            spent += getattr(model, "total_tokens", 0) - start
            ran += 1
            _adopt_strays(task, before_submitted)

            new = sorted(set(_draft_names(task)) - before_drafts)
            progress.all_drafts.extend(new)
            progress.pending.extend(new)
            _flush(env, task, progress)

    return ran


SIBLING_FAMILIES = True         # functions with the same shape are tested together
SIBLING_SIMILARITY = 0.82       # shapes at least this similar make two functions siblings
SIBLING_MIN_CHARS = 120
SIBLING_MAX_CHARS = 4000
MAX_SIBLINGS = 7


def _shape(source):
    """The code with names and numbers blanked out: functions that do the same under other names look alike."""
    tokens = []

    try:
        for token in tokenize.generate_tokens(io.StringIO(source).readline):
            if token.type == tokenize.NAME:
                tokens.append(token.string if keyword.iskeyword(token.string) else "N")
            elif token.type == tokenize.NUMBER:
                tokens.append("D")
            elif token.type == tokenize.STRING:
                tokens.append("S")
            elif token.type == tokenize.OP:
                tokens.append(token.string)

    except (tokenize.TokenError, IndentationError, SyntaxError):
        pass

    return tokens


def _names_related(first, second):
    """Same function name (a method of two classes) or a shared stem (`lru_cache` and `lfu_cache`)."""
    a, b = first.strip("_"), second.strip("_")

    if not a or not b:
        return False

    if a == b:
        return True

    prefix = len(os.path.commonprefix([a, b]))
    suffix = len(os.path.commonprefix([a[::-1], b[::-1]]))
    return max(prefix, suffix) >= 4


def _sibling_families(units):
    """Merge units that look alike into one family (`lru_cache`, `lfu_cache`, `fifo_cache` ...).

    Siblings have almost the same code (names and numbers blanked out) and related names. Each of them may be
    wrong in its own way, so one conversation tests all of them with the same checks. The unit with the most
    survivors leads: its siblings are listed in lead["siblings"] and leave the list. A sibling must look like the
    lead itself (no chains of look-alikes).
    """
    candidates = [
        unit for unit in units
        if unit["rows"] and SIBLING_MIN_CHARS <= len(unit.get("text") or unit["source"]) <= SIBLING_MAX_CHARS
    ]
    candidates.sort(key=lambda unit: (-unit["survivors"], unit["slug"]))
    shapes = {id(unit): _shape(unit.get("text") or unit["source"]) for unit in candidates}
    owned = set()

    for lead in candidates:
        if id(lead) in owned:
            continue

        owned.add(id(lead))
        a = shapes[id(lead)]
        found = []

        if not a:
            continue

        for other in candidates:
            if id(other) in owned or len(found) >= MAX_SIBLINGS:
                continue

            b = shapes[id(other)]

            if not b or min(len(a), len(b)) < 0.7 * max(len(a), len(b)):
                continue

            if not _names_related(lead.get("method") or lead["name"], other.get("method") or other["name"]):
                continue

            if difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() >= SIBLING_SIMILARITY:
                found.append(other)
                owned.add(id(other))

        if found:
            lead["siblings"] = found

    removed = {id(sibling) for unit in candidates for sibling in unit.get("siblings", [])}
    return [unit for unit in units if id(unit) not in removed]


def _import_line_of(unit):
    line = unit.get("import_line")

    if line is None:
        line = f"from {unit['module']} import {unit['name']}" if unit.get("module") else ""

    return line


def _source_difference(lead, sibling, cap=700):
    """The lines in which a sibling differs from the leading unit: where the family members disagree."""
    diff = difflib.unified_diff(
        (lead.get("text") or lead["source"]).splitlines(),
        (sibling.get("text") or sibling["source"]).splitlines(),
        lineterm="", n=0,
    )
    lines = [line for line in diff if line[:1] in "+-" and not line.startswith(("+++", "---"))]
    return "\n".join(lines)[:cap]


def _sibling_text(lead):
    """The siblings of a unit for the prompt: where they are, which of their lines the tests miss, how they differ."""
    blocks = []

    for sibling in lead.get("siblings", []):
        head = f"### `{sibling['name']}` ({sibling['file']})"
        line = _import_line_of(sibling)

        if line:
            head += f", import it with `{line}`"

        text = head + "\n" + _format_hints(sibling["rows"], notes=sibling.get("notes"), limit=6, cap=1100)
        difference = _source_difference(lead, sibling)

        if difference:
            text += (
                f"\nHow its source differs from `{lead['name']}` ('-' lines are in `{lead['name']}`, "
                f"'+' lines in `{sibling['name']}`):\n```\n{difference}\n```"
            )

        blocks.append(text)

    return "\n\n".join(blocks)[:7000]


STRATEGY_WEIGHT = 0.1         # how much the planner's risk score (0-10) raises a unit's priority


def _strategy_plans(workspace, units):
    """Run the strategy planner (strategies/) on each unit's function: risk score, techniques, guidance.

    Adds unit["plan"] (text for the prompt) and unit["plan_risk"] (0-10). Units the planner cannot place
    get an empty plan and risk 0."""
    for unit in units:
        unit["plan"], unit["plan_risk"] = "", 0

    if analyze_source is None:
        return

    analyses = {}

    for unit in units:
        relative = unit.get("file")

        if relative not in analyses:
            try:
                analyses[relative] = analyze_source((Path(workspace) / relative).read_text())
            except Exception:
                analyses[relative] = {"functions": []}

        name = unit.get("method") or unit.get("name", "").split(".")[-1]
        start, end = unit.get("start", 0), unit.get("end", 0)
        match = next(
            (item for item in analyses[relative].get("functions", [])
             if item["function"] == name and start <= item["line"] <= end),
            None,
        )

        if match is None:
            continue

        try:
            risk = calculate_risk(match["patterns"])
            techniques = [item["name"] for item in select_strategies(match["features"])]
            guidance = get_mutation_guidance(match["features"])
        except Exception:
            continue

        lines = [
            f"Risk: {risk['level']} ({risk['score']}/10)"
            + (f", from {', '.join(risk['reasons'])}" if risk["reasons"] else ""),
            f"Techniques: {', '.join(techniques)}",
        ]
        lines += [f"- {item['description']} {item['recommendation']}" for item in guidance]
        lines += _old_tool_notes(workspace, unit)
        unit["plan"] = "\n".join(lines)
        unit["plan_risk"] = risk["score"]


_OLD_TOOLS = {}


def _load_tool_module(name):
    """One of the analysis tools in tools/ imported as a module (None when it is missing or broken)."""
    if name not in _OLD_TOOLS:
        try:
            import importlib.machinery
            import importlib.util

            loader = importlib.machinery.SourceFileLoader(f"ta_tool_{name}", str(_tool(name)))
            spec = importlib.util.spec_from_loader(loader.name, loader)
            module = importlib.util.module_from_spec(spec)
            loader.exec_module(module)
            _OLD_TOOLS[name] = module
        except Exception as error:
            print(f"Tool {name} unavailable: {error}")
            _OLD_TOOLS[name] = None
    return _OLD_TOOLS[name]


_TOOL_RESULTS = {}


def _old_tool_notes(workspace, unit):
    """Boundary values (tools/boundary_analysis) and metamorphic relations (tools/metamorphic_testing) for one unit."""
    notes = []
    path = Path(workspace) / unit.get("file", "")

    for name in ("boundary_analysis", "metamorphic_testing"):
        key = (name, str(path))
        if key not in _TOOL_RESULTS:
            module = _load_tool_module(name)
            try:
                _TOOL_RESULTS[key] = module.inspect_file(path) if module else []
            except Exception:
                _TOOL_RESULTS[key] = []

    start, end = unit.get("start", 0), unit.get("end", 0)
    boundaries = [b for b in _TOOL_RESULTS[("boundary_analysis", str(path))]
                  if isinstance(b, dict) and start <= b.get("line", -1) <= end]
    for item in boundaries[:4]:
        values = ", ".join(str(v) for v in item.get("candidates", []))
        notes.append(f"- Boundary (line {item.get('line')}): `{item.get('expression')}` compared with "
                     f"{item.get('boundary')}; try {values}.")

    class_name = unit.get("pattern") if unit.get("is_class") else None
    method = unit.get("method")
    relations = [r for r in _TOOL_RESULTS[("metamorphic_testing", str(path))]
                 if isinstance(r, dict) and r.get("class") == class_name and method in r.get("operations", [])]
    for item in relations[:3]:
        notes.append(f"- Metamorphic relation ({' then '.join(item.get('operations', []))}): "
                     f"{item.get('description', '')} Check it only where the documentation supports it.")

    return notes


def _priority(unit):
    """Survivor lines, raised by the planner's risk score (riskier code first when counts are close)."""
    return unit["survivors"] * (1 + STRATEGY_WEIGHT * unit.get("plan_risk", 0))


def _unit_stage(task, model, env, table, docs, progress):
    """Small documentation-based tests, one conversation per function with survivors."""
    units = []

    if METHOD_UNITS and table:
        try:
            units = _extract_method_units(task.workspace, task.package, table)
        except Exception as error:
            print(f"Function-level units unavailable: {error}")

    method_mode = bool(units)

    if not units:
        units = _extract_units(task.workspace, task.package)

    if not units:
        return 0

    for unit in units:
        rows = _survivor_rows(table, [(unit["file"], unit["start"], unit["end"])], progress.executed)
        unit["rows"] = rows
        unit["open"] = len([row for row in rows if not row["executed"]])
        unit["survivors"] = len(rows)

    if SIBLING_FAMILIES:
        try:
            units = _sibling_families(units)
        except Exception as error:
            print(f"Sibling families unavailable: {error}")

    for unit in units:
        for sibling in unit.get("siblings", []):
            unit["open"] += sibling["open"]
            unit["survivors"] += sibling["survivors"]

    try:
        _strategy_plans(task.workspace, units)
    except Exception as error:
        print(f"Strategy planner failed: {error}")

    for unit in units:
        unit["plan_risk"] = max([unit.get("plan_risk", 0)] + [s.get("plan_risk", 0) for s in unit.get("siblings", [])])

    units.sort(key=lambda unit: (-unit["open"], -_priority(unit), -unit["risk"], unit["slug"]))
    prompts = _load_prompts(task, "unit")
    ran = 0
    failures = 0
    print(f"Unit stage: {len(units)} units.")

    for index, unit in enumerate(units):
        usable = _tokens_left(model) - FINAL_RESERVE_TOKENS

        if usable < MIN_UNIT_TOKENS:
            print("Unit stage: token budget used up.")
            break

        hinted_left = max(1, sum(1 for later in units[index:] if later["open"] > 0))
        cap = max(MIN_UNIT_TOKENS, min(MAX_UNIT_TOKENS, usable // hinted_left))

        if unit.get("siblings"):
            cap = min(usable, int(cap * 1.3))

        if unit["open"] == 0 and usable < 2 * MIN_UNIT_TOKENS:
            continue

        import_line = _import_line_of(unit)
        siblings = unit.get("siblings", [])

        if method_mode:
            doc_names = [(unit["pattern"], METHOD_DOC_CHARS)]

            if not unit["method"].startswith("_"):
                doc_names.append((unit["method"], METHOD_DOC_CHARS // 2))

            for sibling in siblings[:4]:
                doc_names.append((sibling["pattern"], 900))

                if not sibling["method"].startswith("_"):
                    doc_names.append((sibling["method"], 500))

            unit_docs = _merged_doc_excerpts(docs, doc_names)
            unit_tests = _existing_test_excerpts(
                task.workspace, unit["pattern"], cap=METHOD_TEST_CHARS, prefer=unit["method"]
            )
        else:
            unit_docs = _doc_excerpts(docs, unit["name"])
            unit_tests = _existing_test_excerpts(task.workspace, unit["name"])

        variables = {
            "unit_name": unit["name"],
            "unit_slug": unit["slug"],
            "unit_file": unit["file"],
            "import_line": import_line,
            "unit_source": unit["source"],
            "base_source": unit["base_source"],
            "docs": unit_docs,
            "existing_tests": unit_tests,
            "hints": _format_hints(unit["rows"], notes=unit.get("notes"), limit=MAX_HINT_LINES),
            "siblings": _sibling_text(unit) if siblings else "",
            "strategy_plan": unit.get("plan", ""),
        }

        target_rows = unit["rows"] + [row for sibling in siblings for row in sibling["rows"]]
        _write_targets(task, target_rows)
        before_drafts = set(_draft_names(task))
        before_submitted = _listing(task)
        family = f" with {len(siblings)} similar function(s)" if siblings else ""
        print(
            f"Unit {index + 1}/{len(units)}: {unit['name']}{family} "
            f"({unit['survivors']} survivor lines, planner risk {unit.get('plan_risk', 0)}/10, cap {cap:,} tokens)"
        )
        ok = _conversation(task, model, env, prompts, unit["slug"], cap, UNIT_STEP_LIMIT, variables)
        _adopt_strays(task, before_submitted)
        new = sorted(set(_draft_names(task)) - before_drafts)
        progress.all_drafts.extend(new)
        progress.pending.extend(new)
        ran += 1
        failures = 0 if ok else failures + 1

        if len(progress.pending) >= EMIT_EVERY_UNITS:
            _flush(env, task, progress)

        if failures >= 3:
            print("Unit stage: three failed conversations in a row; stopping.")
            break

    return ran


def _fallback_stage(task, model, env, progress):
    """One open conversation, used only when no unit could be built."""
    prompts = _load_prompts(task, "agent")
    before_submitted = _listing(task)
    before_drafts = set(_draft_names(task))
    cap = max(0, _tokens_left(model) - FINAL_RESERVE_TOKENS)
    _conversation(
        task, model, env, prompts, "single", cap, FALLBACK_STEP_LIMIT,
        {"max_tests": MAX_SUBMITTED_TESTS, "tools": getattr(task, "tools", "")},
    )
    _adopt_strays(task, before_submitted)
    new = sorted(set(_draft_names(task)) - before_drafts)
    progress.all_drafts.extend(new)
    progress.pending.extend(new)


def _guard(label, function, *args):
    """Run one stage; a failure in it must not stop the next stages or the final filtering."""
    try:
        return function(*args)
    except Exception as error:
        print(f"{label} failed: {type(error).__name__}: {error}")
        return None


def solve(task, model, env) -> None:
    """Write tests for the project in tests_new/."""
    _ignore_missing_cost(model)
    _ensure_tools_executable()
    workspace = Path(task.workspace)
    (workspace / DRAFTS).mkdir(exist_ok=True)
    (workspace / task.new_tests_dir).mkdir(exist_ok=True)
    progress = _Progress()
    effective_max = min(MAX_SUBMITTED_TESTS, max(0, int(task.max_tests)))

    try:
        data = _mutation_analysis(env, task.package)
        table = _survivors_table(data)
        docs = _read_docs(task.workspace)

        _guard("Documentation stage", _docs_stage, env, task, progress)
        _guard("Container stage", _container_stage, env, task, progress)
        _guard("Found lines", _forget_found, table)
        ran = _guard("Cluster stage", _cluster_stage, task, model, env, table, docs, progress) or 0
        _guard("Filtering after the cluster stage", _flush, env, task, progress)

        if ran:
            _guard("Coverage of the drafts", _executed_lines, env, task, progress)

        ran += _guard("Unit stage", _unit_stage, task, model, env, table, docs, progress) or 0

        if not ran and _tokens_left(model) > 3 * MIN_UNIT_TOKENS:
            _guard("Single conversation", _fallback_stage, task, model, env, progress)

    finally:
        _guard("Final filtering", _flush, env, task, progress)
        names = _draft_names(task)

        if names:
            _guard("Final filtering", _emit, env, task, names, FINAL_EMIT_SECONDS)

        _guard("Cleanup", _clean_submission, task)
        _guard("Test count", _enforce_test_count, env, task.new_tests_dir, effective_max)
