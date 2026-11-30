"""repaircheck: keep a failing new test only if one small code change explains it.

Run from the project workspace after mutation analysis (agent.py calls it):

    python repaircheck.py <tests_dir> [--time SECONDS] [--plus-one]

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
PER_RUN_SECONDS = 45   # generous: a busy machine must not turn a fix into 'no fix'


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


def wait_all(running, timeout):
    """Wait for {pid: info}; kill children that run too long. Yields (info, finished)."""
    while running:
        for pid in list(running):
            info, started = running[pid]
            done, _ = os.waitpid(pid, os.WNOHANG)
            if not done and time.time() - started > timeout:
                os.kill(pid, signal.SIGKILL)
                os.waitpid(pid, 0)
                done = True
            if done:
                del running[pid]
                yield info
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
    budget = float(sys.argv[sys.argv.index("--time") + 1]) if "--time" in sys.argv else 90
    started = time.time()
    sys.dont_write_bytecode = True
    import pytest  # noqa: F401  (loaded once, reused by every forked run)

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

        # 1. Which new tests fail on the current (buggy) code?
        if "failing" not in state:
            out = tmp / "base.json"
            pid = fork_pytest(dirs[0], [Path(tests_dir).name], str(out))
            list(wait_all({pid: (None, time.time())}, 120))
            base = json.loads(out.read_text()) if out.exists() else {}
            state = {"failing": sorted(n for n, o in base.items() if o == "failed"),
                     "tried": [], "repairable": {}, "checked": {}}
        failing = state["failing"]

        # 2. Candidate repairs: mutants the existing tests do not catch, then unjudged ones.
        mutants = tool.generate(package)
        candidates = [m for m in mutants if results.get(m["id"]) in ("survived", "uncovered")]
        # Not yet judged, or only timed out so far: still possible fixes (checked against the
        # existing tests before they count).
        candidates += [m for m in mutants if results.get(m["id"]) in (None, "timeout")]
        tried = set(state["tried"])
        queue = [m for m in candidates if m["id"] not in tried]

        def apply(workdir, m):
            path = Path(workdir) / m["file"]
            text = path.read_text()
            path.write_text(text[:m["start"]] + m["replacement"] + text[m["end"]:])
            return path, text

        while failing and queue and time.time() - started < budget:
            running, free = {}, list(range(workers))
            batch = []
            while queue and free:
                m = queue.pop(0)
                w = free.pop()
                path, text = apply(dirs[w], m)
                out = tmp / f"r{w}.json"
                if out.exists():
                    out.unlink()
                pid = fork_pytest(dirs[w], failing, str(out))
                running[pid] = ((m, w, path, text, out), time.time())
                batch.append(m)
            for (m, w, path, text, out) in wait_all(running, PER_RUN_SECONDS):
                fixed = []
                if out.exists():
                    outcome = json.loads(out.read_text())
                    fixed = [n for n in failing if outcome.get(n) == "passed"]
                if fixed and results.get(m["id"]) not in ("survived", "uncovered"):
                    # Unjudged mutant: it only counts if the existing tests still pass.
                    check = tmp / f"c{w}.json"
                    pid = fork_pytest(dirs[w], ["tests"], str(check))
                    list(wait_all({pid: (None, time.time())}, 180))
                    existing = json.loads(check.read_text()) if check.exists() else {}
                    if not existing or any(o == "failed" for o in existing.values()):
                        fixed = []
                path.write_text(text)
                state["tried"].append(m["id"])
                change = f'{m["file"]}:{m["line"]} {m["original"]} -> {m["replacement"] or "(removed)"}'
                for n in fixed:
                    state["repairable"].setdefault(n, []).append(change)
                if fixed:
                    state.setdefault("fixers", {})[m["id"]] = len(fixed)
        # 3. Several bugs at once: apply every confirmed single fix together, then see
        #    which still-unexplained failing tests pass. A test that touches two bugs can
        #    only pass once both are fixed.
        all_tried = all(m["id"] in set(state["tried"]) for m in candidates)
        if failing and all_tried and "combined" not in state and state.get("fixers"):
            by_id = {m["id"]: m for m in mutants}
            chosen, used = [], set()
            for mid, _count in sorted(state["fixers"].items(), key=lambda kv: -kv[1]):
                m = by_id.get(mid)
                if m is None or (m["file"], m["start"]) in used:
                    continue
                used.add((m["file"], m["start"]))
                chosen.append(m)
            originals = {}
            for m in sorted(chosen, key=lambda m: -m["start"]):
                path = Path(dirs[0]) / m["file"]
                originals.setdefault(path, path.read_text())
                text = path.read_text()
                path.write_text(text[:m["start"]] + m["replacement"] + text[m["end"]:])
            check = tmp / "combined_existing.json"
            pid = fork_pytest(dirs[0], ["tests"], str(check))
            list(wait_all({pid: (None, time.time())}, 120))
            existing = json.loads(check.read_text()) if check.exists() else {}
            recovered = []
            if existing and not any(o == "failed" for o in existing.values()):
                rest = [n for n in failing if n not in state["repairable"]]
                out = tmp / "combined.json"
                pid = fork_pytest(dirs[0], rest, str(out))
                list(wait_all({pid: (None, time.time())}, 120))
                outcome = json.loads(out.read_text()) if out.exists() else {}
                recovered = [n for n in rest if outcome.get(n) == "passed"]
                for n in recovered:
                    state["repairable"].setdefault(n, []).append(
                        f"several fixes together ({len(chosen)} small changes)")
            for path, text in originals.items():
                path.write_text(text)
            state["combined"] = {"fixes": len(chosen), "recovered": len(recovered),
                                 "existing_tests_pass": bool(existing) and not any(
                                     o == "failed" for o in existing.values()),
                                 "chosen": [m["id"] for m in chosen]}

        # 4. Broad tests (e.g. property-based) run into several bugs: known fixes plus ONE
        #    more small change. A test that then passes has found that one extra bug.
        combo = state.get("combined") or {}
        if "--plus-one" in sys.argv and failing and "combined" in state \
                and combo.get("existing_tests_pass") and not state.get("plus_done"):
            by_id = {m["id"]: m for m in mutants}
            chosen = [by_id[i] for i in combo.get("chosen", []) if i in by_id]
            taken = {(m["file"], m["start"]) for m in chosen}
            plus_tried = set(state.setdefault("plus_tried", []))
            queue2 = [m for m in candidates if m["id"] not in plus_tried
                      and (m["file"], m["start"]) not in taken]
            while queue2 and time.time() - started < budget:
                rest = [n for n in failing if n not in state["repairable"]]
                if not rest:
                    break
                running, free = {}, list(range(workers))
                while queue2 and free:
                    m = queue2.pop(0)
                    w = free.pop()
                    originals = {}
                    apply_edits(dirs[w], chosen + [m], originals)
                    out = tmp / f"p{w}.json"
                    if out.exists():
                        out.unlink()
                    pid = fork_pytest(dirs[w], rest, str(out))
                    running[pid] = ((m, w, originals, out, rest), time.time())
                for (m, w, originals, out, rest_run) in wait_all(running, PER_RUN_SECONDS):
                    fixed = []
                    if out.exists():
                        outcome = json.loads(out.read_text())
                        fixed = [n for n in rest_run if outcome.get(n) == "passed"]
                    if fixed:
                        # The combination must keep the existing tests passing.
                        check = tmp / f"pc{w}.json"
                        pid = fork_pytest(dirs[w], ["tests"], str(check))
                        list(wait_all({pid: (None, time.time())}, 60))
                        existing = json.loads(check.read_text()) if check.exists() else {}
                        if not existing or any(o == "failed" for o in existing.values()):
                            fixed = []
                    restore(originals)
                    state["plus_tried"].append(m["id"])
                    change = (f'known fixes + {m["file"]}:{m["line"]} {m["original"]} -> '
                              f'{m["replacement"] or "(removed)"}')
                    for n in fixed:
                        state["repairable"].setdefault(n, []).append(change)
            if not queue2:
                state["plus_done"] = True
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
        try:
            STATE.write_text(json.dumps(state))
        except OSError:
            pass

    tried_ids = set(state.get("tried", []))
    combo = state.get("combined") or {}
    plus_needed = "--plus-one" in sys.argv and bool(combo.get("existing_tests_pass")) and any(
        n not in state.get("repairable", {}) for n in state.get("failing", []))
    done = not state.get("failing") \
        or (len(tried_ids) >= len(candidates) and not state.get("fixers")) \
        or (len(tried_ids) >= len(candidates) and "combined" in state
            and (not plus_needed or state.get("plus_done")))
    # All mutants on lines the existing tests do not check have been tried (the rest are
    # mutants the analysis has not judged yet): enough to decide when time runs short.
    known_done = all(m["id"] in tried_ids for m in candidates
                     if results.get(m["id"]) in ("survived", "uncovered"))
    print(json.dumps({"done": done, "known_done": known_done or done,
                      "tried": len(tried_ids), "candidates": len(candidates),
                      "combined": {k: v for k, v in (state.get("combined") or {}).items()
                                   if k != "chosen"},
                      "plus_tried": len(state.get("plus_tried", [])),
                      "failing": state.get("failing", []),
                      "repairable": state.get("repairable", {})}))


if __name__ == "__main__":
    if len(sys.argv) >= 2 and not sys.argv[1].startswith("-"):
        main()
    else:
        print(__doc__)
