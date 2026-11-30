"""repaircheck: keep a failing new test only if one small code change explains it.

Run from the project workspace after mutation analysis (agent.py calls it):

    python repaircheck.py <tests_dir> [--time SECONDS]

Idea (mutation-based oracle check). The agent sees buggy code, so a new test that
fails is either a bug-finder or a wrong test. The bugs we look for are small code
changes: a wrong comparison, an off-by-one constant, a wrong operator. If a failing
test has found such a bug, then undoing it - one small change on a line the
existing tests do not check - makes the test pass while the existing tests still
pass. A test with a wrong expected value usually cannot be "repaired" that way.

For every mutant the existing tests do not catch (from .mutants_cache.json, written
by tools/mutants), the failing tests are run against the mutated code. A failing
test that passes under at least one such mutant is "repairable". The script prints
JSON: {"done": bool, "failing": [...], "repairable": {nodeid: [change, ...]}}.
Progress is saved in .repaircheck_state.json, so calling it again continues.
"""

import json
import os
import shutil
import signal
import sys
import tempfile
import time
from importlib.machinery import SourceFileLoader
from pathlib import Path

STATE = Path(".repaircheck_state.json")
PER_RUN_SECONDS = 45   # a busy machine must not turn a fix into 'no fix'
SETUP_LIMIT = 100      # one-off runs at the start of a call; the agent's command limit is 120 s
HARD_CAP = 105         # no call ever runs longer than this


class Recorder:
    def __init__(self):
        self.results = {}

    def pytest_runtest_logreport(self, report):
        if report.when == "call" or (report.when == "setup" and report.failed):
            self.results[report.nodeid] = report.outcome


def fork_pytest(workdir, args, out_path):
    """Run pytest in a forked child (pytest is already imported); return its pid."""
    pid = os.fork()
    if pid:
        return pid
    try:
        os.chdir(workdir)
        sys.path.insert(0, workdir)
        devnull = os.open(os.devnull, os.O_WRONLY)
        os.dup2(devnull, 1)
        os.dup2(devnull, 2)
        import pytest
        recorder = Recorder()
        pytest.main(["-q", "-p", "no:cacheprovider", "-o", "addopts=", *args], plugins=[recorder])
        Path(out_path).write_text(json.dumps(recorder.results))
        os._exit(0)
    except BaseException:
        os._exit(99)


def fork_coverage(workdir, package_name, args, out_path):
    """Run pytest in a child and record which package lines it executes (Python 3.12+)."""
    pid = os.fork()
    if pid:
        return pid
    try:
        os.chdir(workdir)
        sys.path.insert(0, workdir)
        devnull = os.open(os.devnull, os.O_WRONLY)
        os.dup2(devnull, 1)
        os.dup2(devnull, 2)
        root = os.path.realpath(os.path.join(workdir, package_name)) + os.sep
        executed = set()
        monitoring = sys.monitoring
        tool = monitoring.COVERAGE_ID

        def on_line(code, line):
            path = os.path.realpath(code.co_filename)
            if path.startswith(root):
                executed.add(f"{os.path.relpath(path, workdir)}:{line}")
            return monitoring.DISABLE

        monitoring.use_tool_id(tool, "repaircheck")
        monitoring.register_callback(tool, monitoring.events.LINE, on_line)
        monitoring.set_events(tool, monitoring.events.LINE)
        import pytest
        pytest.main(["-q", "-p", "no:cacheprovider", "-o", "addopts=", *args])
        Path(out_path).write_text(json.dumps(sorted(executed)))
        os._exit(0)
    except BaseException:
        os._exit(99)


def wait_all(running, timeout):
    """Wait for {pid: info}; kill children that run too long. Yields (info, killed)."""
    while running:
        for pid in list(running):
            info, started = running[pid]
            done, _ = os.waitpid(pid, os.WNOHANG)
            killed = False
            if not done and time.time() - started > timeout:
                os.kill(pid, signal.SIGKILL)
                os.waitpid(pid, 0)
                done = killed = True
            if done:
                del running[pid]
                yield info, killed
        time.sleep(0.005)


def apply_edits(workdir, edits, originals):
    """Write each file with all edits applied to its ORIGINAL text (offsets are original)."""
    by_file = {}
    for m in edits:
        by_file.setdefault(m["file"], []).append(m)
    for file, items in by_file.items():
        path = Path(workdir) / file
        text = originals.setdefault(path, path.read_text())
        for m in sorted(items, key=lambda m: -m["start"]):
            text = text[:m["start"]] + m["replacement"] + text[m["end"]:]
        path.write_text(text)


def restore(originals):
    for path, text in originals.items():
        path.write_text(text)


def load_mutants_tool():
    path = Path(__file__).resolve().parent / "tools" / "mutants"
    return SourceFileLoader("mutants_tool", str(path)).load_module()


def main():
    tests_dir = sys.argv[1]
    budget = float(sys.argv[sys.argv.index("--time") + 1]) if "--time" in sys.argv else 60
    started = time.time()
    deadline = started + budget
    sys.dont_write_bytecode = True
    import pytest  # noqa: F401  (loaded once, reused by every forked run)

    def left():
        return deadline - time.time()

    tool = load_mutants_tool()
    package = tool.find_package()
    try:
        cache = json.loads(Path(".mutants_cache.json").read_text())
    except (OSError, ValueError):
        print(json.dumps({"done": True, "error": "no mutation analysis cache", "failing": [], "repairable": {}}))
        return
    results = cache.get("results", {})

    state = {}
    if STATE.exists():
        try:
            state = json.loads(STATE.read_text())
        except ValueError:
            state = {}

    candidates = []
    tmp = Path(tempfile.mkdtemp(prefix="repaircheck-"))
    try:
        workers = max(1, min(4, os.cpu_count() or 1))
        dirs = []
        for n in range(workers):
            d = tmp / f"w{n}"
            d.mkdir()
            ignore = shutil.ignore_patterns("__pycache__")
            shutil.copytree(package, d / package.name, ignore=ignore)
            shutil.copytree(tests_dir, d / Path(tests_dir).name, ignore=ignore)
            shutil.copytree("tests", d / "tests", ignore=ignore)
            dirs.append(str(d))

        # Every wait below is cut off at this call's deadline; work that is cut off is
        # NOT recorded, so the next call simply redoes it. A call never overruns.
        def run_one(workdir, args, out, limit, coverage=False):
            if out.exists():
                out.unlink()
            pid = (fork_coverage(workdir, package.name, args, str(out)) if coverage
                   else fork_pytest(workdir, args, str(out)))
            [(_info, killed)] = list(wait_all({pid: (None, time.time())}, max(1.0, min(limit, left()))))
            return not killed and out.exists()

        # One-off steps get their own limit (still under the 120 s command limit), so a slow
        # machine always makes progress even when a single run is longer than the call budget.
        def run_setup(args, out, coverage=False):
            if out.exists():
                out.unlink()
            pid = (fork_coverage(dirs[0], package.name, args, str(out)) if coverage
                   else fork_pytest(dirs[0], args, str(out)))
            limit = max(10.0, SETUP_LIMIT - (time.time() - started))
            [(_info, killed)] = list(wait_all({pid: (None, time.time())}, limit))
            return not killed and out.exists()

        # 1. Which new tests fail on the current (buggy) code?
        if "failing" not in state:
            out = tmp / "base.json"
            if not run_setup([Path(tests_dir).name], out):
                raise TimeoutError
            base = json.loads(out.read_text())
            state = {"failing": sorted(n for n, o in base.items() if o == "failed"),
                     "tried": [], "repairable": {}, "verify": {}}
        failing = state["failing"]

        # 1b. Which package lines do the failing tests run? A fix can only be on one of them.
        if failing and "executed" not in state and getattr(sys, "monitoring", None):
            out = tmp / "covered.json"
            if run_setup(failing, out, coverage=True):
                state["executed"] = json.loads(out.read_text())
            else:
                state["executed"] = []  # too slow to record: try every candidate instead
            if left() < 5:
                raise TimeoutError
        executed = set(state.get("executed") or [])

        # 2. Candidate fixes: mutants the existing tests do not catch, then unjudged ones
        #    (including repair-only operators), only on lines the failing tests execute.
        mutants = tool.generate(package)
        by_id = {m["id"]: m for m in mutants}
        candidates = [m for m in mutants if results.get(m["id"]) in ("survived", "uncovered")]
        candidates += [m for m in mutants if results.get(m["id"]) in (None, "timeout")]
        if executed:
            candidates = [m for m in candidates if f'{m["file"]}:{m["line"]}' in executed]

        def record(m, fixed):
            change = f'{m["file"]}:{m["line"]} {m["original"]} -> {m["replacement"] or "(removed)"}'
            for n in fixed:
                state["repairable"].setdefault(n, []).append(change)

        # 2a. Unjudged fixes found earlier: confirm the existing tests still pass with them.
        for number, (mid, fixed) in enumerate(list(state["verify"].items())):
            if number and left() < 5:
                break
            m = by_id.get(mid)
            if m is None:
                del state["verify"][mid]
                continue
            path = Path(dirs[0]) / m["file"]
            text = path.read_text()
            path.write_text(text[:m["start"]] + m["replacement"] + text[m["end"]:])
            out = tmp / "verify.json"
            if out.exists():
                out.unlink()
            pid = fork_pytest(dirs[0], ["tests"], str(out))
            [(_info, killed)] = list(wait_all({pid: (None, time.time())},
                                              max(10.0, started + HARD_CAP - time.time())))
            ok = not killed and out.exists()
            path.write_text(text)
            if not ok:
                cuts = state.setdefault("verify_cuts", {})
                cuts[mid] = cuts.get(mid, 0) + 1
                if cuts[mid] >= 2:
                    del state["verify"][mid]  # existing tests too slow to confirm: give up on it
                break  # cut off by the deadline: try again next call
            existing = json.loads(out.read_text())
            if existing and not any(o == "failed" for o in existing.values()):
                record(m, fixed)
            del state["verify"][mid]

        # 2b. Try each candidate on the failing tests.
        tried = set(state["tried"])
        queue = [m for m in candidates if m["id"] not in tried]
        first_batch = True  # every call makes progress, however slow the machine
        while failing and queue and (first_batch or left() > 5):
            first_batch = False
            running, free = {}, list(range(workers))
            while queue and free:
                m = queue.pop(0)
                w = free.pop()
                path = Path(dirs[w]) / m["file"]
                text = path.read_text()
                path.write_text(text[:m["start"]] + m["replacement"] + text[m["end"]:])
                out = tmp / f"r{w}.json"
                if out.exists():
                    out.unlink()
                pid = fork_pytest(dirs[w], failing, str(out))
                running[pid] = ((m, w, path, text, out, time.time()), time.time())
            # The budget only decides when to START a batch; a started batch may finish (up to
            # its own limit, and never past the hard cap) so slow machines still make progress.
            hard_left = started + HARD_CAP - time.time()
            for (m, w, path, text, out, t0), killed in wait_all(
                    running, max(1.0, min(PER_RUN_SECONDS, hard_left))):
                path.write_text(text)
                if killed and time.time() - t0 < PER_RUN_SECONDS - 1:
                    continue  # cut off by the hard cap, not by its own limit: retry next call
                fixed = []
                if out.exists():
                    outcome = json.loads(out.read_text())
                    fixed = [n for n in failing if outcome.get(n) == "passed"]
                state["tried"].append(m["id"])
                if not fixed:
                    continue
                if results.get(m["id"]) in ("survived", "uncovered"):
                    record(m, fixed)
                else:
                    state["verify"][m["id"]] = fixed  # check the existing tests first
    except TimeoutError:
        pass
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
        try:
            STATE.write_text(json.dumps(state))
        except OSError:
            pass

    tried_ids = set(state.get("tried", []))
    done = "failing" in state and (not state["failing"] or (
        all(m["id"] in tried_ids for m in candidates) and not state.get("verify")))
    # Every mutant on a line the existing tests do not check has been tried (the rest are
    # unjudged ones): enough to decide when time runs short.
    known_done = "failing" in state and not state.get("verify") and all(
        m["id"] in tried_ids for m in candidates if results.get(m["id"]) in ("survived", "uncovered"))
    print(json.dumps({"done": done, "known_done": known_done or done,
                      "tried": len(tried_ids), "candidates": len(candidates),
                      "failing": state.get("failing", []),
                      "repairable": state.get("repairable", {})}))


if __name__ == "__main__":
    if len(sys.argv) >= 2 and not sys.argv[1].startswith("-"):
        main()
    else:
        print(__doc__)
