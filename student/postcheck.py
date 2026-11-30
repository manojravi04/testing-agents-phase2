"""postcheck: remove new tests that are broken rather than bug-finding.

Run from the project workspace after the model has written its tests:

    python postcheck.py tests_new <package>

The agent sees the buggy code, so a failing assertion may be a real bug and is
kept. What is removed is what can only be a broken test, because each one costs
half a point as a false alarm and finds nothing:

1. Relative imports copied from tests/ (``from .context import pkg``) are
   rewritten to ``import pkg``: tests_new/ is not a package, so the whole file
   would otherwise fail to load.
2. Files that still cannot be collected are deleted.
3. Tests that crash with an error that points at the test itself (TypeError,
   AttributeError, NameError, ImportError, errors in setup/teardown) or that run
   longer than the evaluator's 10 s per-test limit are deleted.
4. The tests are run twice, in opposite orders, as the evaluator does. A test
   whose result changes between the two orders is flaky and is deleted.
5. Tests that use the real clock (time.sleep, time.time, datetime.now, ...) are
   deleted: their result depends on timing, so they give false alarms.
6. Tests whose comments cite the implementation (a line number, "mutation") are
   deleted: their expected values come from the (buggy) code, not the documentation.

Helper modes used by agent.py to check failing tests with the model:
    python postcheck.py --failing tests_new            failing tests as JSON
    python postcheck.py --docs <package> NAME ...      docstrings for names as JSON
    python postcheck.py --remove FILE NAME ...         delete tests by name
"""

import ast
import json
import re
import signal
import subprocess
import sys
import tempfile
from pathlib import Path

PER_TEST_SECONDS = 8          # evaluator limit is 10 s
RUN_SECONDS = 35              # one pytest run; three runs stay under a 120 s command
TEST_BUG_ERRORS = {
    "TypeError", "AttributeError", "NameError", "UnboundLocalError", "ImportError",
    "ModuleNotFoundError", "SyntaxError", "IndentationError", "RecursionError",
    "FixtureLookupError", "PostcheckTimeout",
}


REAL_CLOCK = re.compile(
    r"\btime\.(sleep|time|monotonic|perf_counter|process_time)\s*\(|"
    r"\b(datetime|date)\.(now|today|utcnow)\s*\(|^\s*from\s+time\s+import\s+.*\bsleep\b",
    re.MULTILINE)


CITES_CODE = re.compile(r"\bline\s+\d+\b|\bmutat", re.IGNORECASE)


class PostcheckTimeout(Exception):
    pass


# ----------------------------------------------------------------- child: one pytest run

class Recorder:
    """pytest plugin: record each test's outcome and the type of its exception."""

    def __init__(self, reverse):
        self.reverse = reverse
        self.results = {}
        self.messages = {}
        self.broken_files = []

    def pytest_collection_modifyitems(self, items):
        if self.reverse:
            items.reverse()

    def pytest_collectreport(self, report):
        if report.failed and report.nodeid:
            self.broken_files.append(report.nodeid.split("::")[0])

    def pytest_runtest_call(self, item):
        signal.signal(signal.SIGALRM, _alarm)
        signal.alarm(PER_TEST_SECONDS)

    def pytest_runtest_teardown(self, item):
        signal.alarm(0)

    def pytest_runtest_makereport(self, item, call):
        if call.excinfo is None:
            self.results.setdefault(item.nodeid, ("passed", ""))
            return
        if call.excinfo.errisinstance(__import__("_pytest").outcomes.Skipped):
            self.results[item.nodeid] = ("skipped", "")
            return
        name = call.excinfo.typename
        if call.when != "call":
            name = name if name in TEST_BUG_ERRORS else "SetupError"
        elif name in LIBRARY_CRASH_ERRORS and _crashed_in_project(call.excinfo):
            # The project's own code crashed (e.g. compared None, called a missing method):
            # that can be the bug itself, so it is not a broken test. The repair check
            # decides whether one small code change explains it.
            name = "ProjectCrash:" + name
        previous = self.results.get(item.nodeid, ("passed", ""))[0]
        if previous != "failed":
            self.results[item.nodeid] = ("failed", name)
            try:
                self.messages[item.nodeid] = _short_failure(str(call.excinfo.getrepr(style="short")))
            except Exception:
                self.messages[item.nodeid] = name


LIBRARY_CRASH_ERRORS = {"TypeError", "AttributeError", "UnboundLocalError", "RecursionError"}


def _crashed_in_project(excinfo):
    """True when the exception was raised implicitly inside the project's source code
    (not in a test file, not in an installed library, and not by an explicit `raise`,
    which is the project rejecting the input on purpose)."""
    try:
        entry = excinfo.traceback[-1]
        path = Path(str(entry.path)).resolve()
        statement = str(entry.statement).strip()
    except Exception:
        return False
    try:
        rel = path.relative_to(Path.cwd().resolve())
    except ValueError:
        return False
    parts = rel.parts
    if any(p in ("tests", "tests_new", "test", "testing") for p in parts[:-1]):
        return False
    if parts[-1].startswith("test_") or parts[-1].endswith("_test.py") or parts[-1] == "conftest.py":
        return False
    if any(p in ("site-packages", "dist-packages", ".venv", "venv") for p in parts):
        return False
    return not statement.startswith("raise")


FRAME = re.compile(r"^\S.*:\d+: in ")


def _short_failure(text):
    """Keep traceback frames from the tests and the project; drop pytest/library internals."""
    kept, keep = [], True
    for line in text.splitlines():
        if FRAME.match(line):
            keep = "site-packages" not in line and "/lib/python" not in line
        if keep or line.startswith("E "):
            kept.append(line)
    return "\n".join(kept)[-1500:]


def _alarm(signum, frame):
    raise PostcheckTimeout(f"test ran longer than {PER_TEST_SECONDS}s")


def run_once(tests_dir, reverse, out_path):
    sys.path.insert(0, str(Path.cwd()))  # like `python -m pytest`: the project must be importable
    import pytest
    recorder = Recorder(reverse)
    pytest.main(["-q", "-p", "no:cacheprovider", "--no-header", "-o", "addopts=", tests_dir],
                plugins=[recorder])
    Path(out_path).write_text(json.dumps({"results": recorder.results,
                                          "messages": recorder.messages,
                                          "broken_files": recorder.broken_files}))


def run_tests(tests_dir, reverse):
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "out.json"
        try:
            subprocess.run([sys.executable, __file__, "--run-once", tests_dir,
                            "reverse" if reverse else "forward", str(out)],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                           timeout=RUN_SECONDS)
        except subprocess.TimeoutExpired:
            return None
        if not out.exists():
            return None
        return json.loads(out.read_text())


# ----------------------------------------------------------------- editing test files

def fix_imports(path, package):
    """Rewrite relative imports, which cannot work in tests_new/, to plain imports."""
    text = path.read_text()
    fixed = []
    changed = False
    pattern = re.compile(r"^(\s*)from\s+(\.[\w.]*|tests(?:\.[\w.]*)?)\s+import\s+(.+?)\s*$")
    for line in text.splitlines():
        match = pattern.match(line)
        if match:
            indent, _source, names = match.groups()
            names = [n.strip().split(" as ")[0] for n in names.strip("()").split(",")]
            changed = True
            if package in names:
                fixed.append(f"{indent}import {package}")
            continue
        fixed.append(line)
    if changed:
        path.write_text("\n".join(fixed) + "\n")
    return changed


def remove_tests(path, names):
    """Remove test functions or methods (by name, 'Class::method' for methods)."""
    tree = ast.parse(path.read_text())
    top = {n for n in names if "::" not in n}
    methods = {}
    for n in names:
        if "::" in n:
            cls, meth = n.split("::", 1)
            methods.setdefault(cls, set()).add(meth)
    body = []
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name in top:
            continue
        if isinstance(node, ast.ClassDef) and node.name in methods:
            node.body = [m for m in node.body
                         if not (isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef))
                                 and m.name in methods[node.name])] or [ast.Pass()]
        body.append(node)
    tree.body = body
    if not any(_has_test(node) for node in tree.body):
        path.unlink()
        return
    path.write_text(ast.unparse(tree) + "\n")


def test_nodes(tree):
    """(name, node, class node or None) for each test function or method."""
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test"):
            yield node.name, node, None
        elif isinstance(node, ast.ClassDef):
            for m in node.body:
                if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef)) and m.name.startswith("test"):
                    yield f"{node.name}::{m.name}", m, node


def code_citing_tests(path):
    text = path.read_text()
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return set()
    found = set()
    for name, node, _ in test_nodes(tree):
        segment = ast.get_source_segment(text, node) or ""
        commentary = "\n".join(line for line in segment.splitlines()
                               if line.strip().startswith("#"))
        doc = ast.get_docstring(node) or ""
        if CITES_CODE.search(commentary + "\n" + doc):
            found.add(name)
    return found


def real_clock_tests(path):
    text = path.read_text()
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return set()
    return {name for name, node, _ in test_nodes(tree)
            if REAL_CLOCK.search(ast.get_source_segment(text, node) or "")}


def failing_tests(tests_dir):
    """Failing tests with their source, the top of their file and the failure message."""
    run = run_tests(tests_dir, reverse=False)
    if run is None:
        return []
    found = []
    for nodeid, (outcome, error) in run["results"].items():
        if outcome != "failed":
            continue
        file, name = test_key(nodeid)
        path = Path(file)
        if not path.exists():
            continue
        text = path.read_text()
        tree = ast.parse(text)
        source, header = "", ""
        first_test = None
        for test_name, node, cls in test_nodes(tree):
            first_test = first_test or (cls or node)
            if test_name == name:
                target = cls if cls is not None else node
                source = ast.get_source_segment(text, target) or ""
        if first_test is not None:
            header = "\n".join(text.splitlines()[:first_test.lineno - 1])
        found.append({"nodeid": nodeid, "file": file, "name": name, "error": error,
                      "message": run.get("messages", {}).get(nodeid, error),
                      "source": source[:4000], "header": header[:2000]})
    return found


def check_file(test_file):
    """Whether one test file loads, how many tests it has, and which fail (with why)."""
    run = run_tests(test_file, reverse=False)
    if run is None:
        return {"timeout": True, "broken": False, "total": 0, "failing": []}
    failing = [t for t in failing_from(run)]
    return {"timeout": False, "broken": bool(run["broken_files"]),
            "total": len(run["results"]), "failing": failing}


def failing_from(run):
    for nodeid, (outcome, error) in run["results"].items():
        if outcome == "failed":
            file, name = test_key(nodeid)
            yield {"nodeid": nodeid, "file": file, "name": name, "error": error,
                   "message": run.get("messages", {}).get(nodeid, error)}


def collection_error(test_file):
    """The error text pytest prints when a file cannot be loaded (for a repair prompt)."""
    try:
        out = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider",
                              "--co", test_file], capture_output=True, text=True, timeout=30)
        return _short_failure(out.stdout + out.stderr)
    except Exception as error:
        return str(error)


def docs_for(package, names):
    """Docstrings and signatures of the package's public objects whose names appear in NAMES."""
    import importlib
    import inspect
    import pkgutil
    sys.path.insert(0, str(Path.cwd()))
    wanted = set(names)
    out = {}
    try:
        root = importlib.import_module(package)
    except Exception as error:
        return {"error": str(error)}
    modules = [root]
    for info in pkgutil.iter_modules(getattr(root, "__path__", []), package + "."):
        try:
            modules.append(importlib.import_module(info.name))
        except Exception:
            pass

    def describe(obj, label):
        try:
            signature = str(inspect.signature(obj))
        except (TypeError, ValueError):
            signature = ""
        doc = inspect.getdoc(obj) or "(no docstring)"
        out[label] = f"{label}{signature}\n{doc[:1500]}"

    for module in modules:
        for attr, obj in vars(module).items():
            if attr.startswith("_") or getattr(obj, "__module__", "").split(".")[0] != package:
                continue
            if inspect.isclass(obj):
                if attr in wanted and attr not in out:
                    describe(obj, attr)
                for meth in wanted:
                    member = obj.__dict__.get(meth)
                    if member is not None and f"{attr}.{meth}" not in out and callable(member):
                        describe(member, f"{attr}.{meth}")
            elif inspect.isfunction(obj) and attr in wanted and attr not in out:
                describe(obj, attr)
    return out


def _has_test(node):
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        return node.name.startswith("test")
    if isinstance(node, ast.ClassDef):
        return any(isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef)) and m.name.startswith("test")
                   for m in node.body)
    return False


def test_key(nodeid):
    """'tests_new/test_x.py::Cls::test_y[1]' -> ('tests_new/test_x.py', 'Cls::test_y')."""
    parts = nodeid.split("::")
    return parts[0], "::".join(p.split("[")[0] for p in parts[1:])


# ----------------------------------------------------------------- main

def main(tests_dir, package):
    directory = Path(tests_dir)
    files = sorted(directory.glob("test_*.py"))
    if not files:
        print("postcheck: no test files")
        return
    fixed = [f.name for f in files if fix_imports(f, package)]
    if fixed:
        print(f"postcheck: fixed relative imports in {', '.join(fixed)}")

    clock = 0
    for path in sorted(directory.glob("test_*.py")):
        names = real_clock_tests(path)
        if names:
            clock += len(names)
            remove_tests(path, names)
    if clock:
        print(f"postcheck: removed {clock} test(s) that use the real clock")
    citing = 0
    for path in sorted(directory.glob("test_*.py")):
        names = code_citing_tests(path)
        if names:
            citing += len(names)
            remove_tests(path, names)
    if citing:
        print(f"postcheck: removed {citing} test(s) whose comments cite the implementation")

    forward = run_tests(tests_dir, reverse=False)
    if forward is None:
        print("postcheck: tests did not finish in time; leaving them unchanged")
        return
    reverse = run_tests(tests_dir, reverse=True) or {"results": {}, "broken_files": []}

    for name in sorted(set(forward["broken_files"])):
        path = Path(name)
        if path.exists() and path.parent.resolve() == directory.resolve():
            path.unlink()
            print(f"postcheck: removed {path.name}: it cannot be loaded")

    removals = {}
    reasons = {}
    for nodeid, (outcome, error) in forward["results"].items():
        other = reverse["results"].get(nodeid)
        reason = None
        if outcome == "failed" and (error in TEST_BUG_ERRORS or error == "SetupError"):
            reason = error
        elif other is not None and other[0] != outcome:
            reason = "flaky (result depends on test order)"
        if reason:
            file, name = test_key(nodeid)
            removals.setdefault(file, set()).add(name)
            reasons[reason] = reasons.get(reason, 0) + 1
    for file, names in removals.items():
        path = Path(file)
        if path.exists() and path.parent.resolve() == directory.resolve():
            remove_tests(path, names)

    removed = sum(len(n) for n in removals.values())
    kept = sum(1 for o, _ in forward["results"].values() if o == "failed") - sum(
        1 for nid, (o, e) in forward["results"].items()
        if o == "failed" and test_key(nid)[1] in removals.get(test_key(nid)[0], set()))

    # Confirm the edited files still load; drop any that do not.
    check = run_tests(tests_dir, reverse=False)
    if check is not None:
        for name in sorted(set(check["broken_files"])):
            path = Path(name)
            if path.exists() and path.parent.resolve() == directory.resolve():
                path.unlink()
                print(f"postcheck: removed {path.name}: it cannot be loaded after editing")
        total = len(check["results"])
        failing = sum(1 for o, _ in check["results"].values() if o == "failed")
        print(f"postcheck: removed {removed} broken test(s) {reasons or ''}; "
              f"{total} tests remain, {failing} of them fail on this (buggy) code")
    else:
        print(f"postcheck: removed {removed} broken test(s) {reasons or ''}; kept failing: {kept}")


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "--failing":
        print(json.dumps(failing_tests(sys.argv[2])))
    elif len(sys.argv) == 3 and sys.argv[1] == "--check":
        result = check_file(sys.argv[2])
        if result["broken"]:
            result["collection_error"] = collection_error(sys.argv[2])
        print(json.dumps(result))
    elif len(sys.argv) >= 3 and sys.argv[1] == "--docs":
        print(json.dumps(docs_for(sys.argv[2], sys.argv[3:])))
    elif len(sys.argv) >= 4 and sys.argv[1] == "--remove":
        target = Path(sys.argv[2])
        if target.exists() and target.name.startswith("test_") and target.suffix == ".py":
            remove_tests(target, set(sys.argv[3:]))
        print("removed")
    elif len(sys.argv) == 5 and sys.argv[1] == "--run-once":
        run_once(sys.argv[2], sys.argv[3] == "reverse", sys.argv[4])
    elif len(sys.argv) == 3:
        main(sys.argv[1], sys.argv[2])
    else:
        print(__doc__)
