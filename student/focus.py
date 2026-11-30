"""focus: collect what the model needs to test one function, and nothing more.

Run from the project workspace (agent.py calls it; it is not a tool for the model):

    python focus.py context <package> <file> <qualname>
    python focus.py coverage <package> <test_file>           lines of the package it runs
    python focus.py conditions <file> <qualname> <line,...>  what leads to each line

prints JSON with:
  source       the function's code (it may be buggy: the docstring is the spec)
  class_info   the enclosing class's docstring and constructor signature
  docs         passages of README / docs/ that mention the class or function
  example      how the existing tests construct and use the class
"""

import ast
import json
import re
import sys
from pathlib import Path

DOC_LIMIT = 2200
EXAMPLE_LIMIT = 1400
SOURCE_LIMIT = 3500


def find_node(tree, qualname):
    """The function node for 'Class.method', 'func' or 'outer.inner', and its class."""
    parts = qualname.split(".")

    def search(body, remaining, cls):
        for node in body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) \
                    and node.name == remaining[0]:
                if len(remaining) == 1:
                    return (node, cls) if not isinstance(node, ast.ClassDef) else (None, None)
                inner_cls = node if isinstance(node, ast.ClassDef) else cls
                found = search(node.body, remaining[1:], inner_cls)
                if found[0] is not None:
                    return found
        return None, None

    return search(tree.body, parts, None)


def class_info(text, cls):
    if cls is None:
        return ""
    lines = [text.splitlines()[cls.lineno - 1].strip()]
    doc = ast.get_docstring(cls) or ""
    if doc:
        lines.append('    """' + doc[:1000] + '"""')
    for node in cls.body:
        if isinstance(node, ast.FunctionDef) and node.name == "__init__":
            header = ast.get_source_segment(text, node) or ""
            lines.append("    " + header.split(":\n")[0].strip() + ": ...")
    return "\n".join(lines)


def doc_passages(qualname, roots):
    """Passages of the documentation that mention the class or the method."""
    parts = qualname.split(".")
    terms = []
    if len(parts) >= 2:
        terms.append(".".join(parts[-2:]))
    name = parts[-1]
    if not name.startswith("_") and len(name) > 3:
        terms.append(name)
    if len(parts) >= 2 and not parts[-2].startswith("_"):
        terms.append(parts[-2])
    files = []
    for root in roots:
        path = Path(root)
        if path.is_file():
            files.append(path)
        elif path.is_dir():
            files.extend(sorted(p for p in path.rglob("*") if p.suffix in (".rst", ".md", ".txt")))
    chunks, used, total = [], set(), 0
    for term in terms:
        pattern = re.compile(r"\b" + re.escape(term) + r"\b")
        for path in files:
            try:
                lines = path.read_text(errors="replace").splitlines()
            except OSError:
                continue
            for i, line in enumerate(lines):
                if not pattern.search(line):
                    continue
                start, end = max(0, i - 2), min(len(lines), i + 14)
                key = (str(path), start // 10)
                if key in used:
                    continue
                used.add(key)
                chunk = f"[{path.name}]\n" + "\n".join(lines[start:end]).strip()
                chunks.append(chunk)
                total += len(chunk)
                if total > DOC_LIMIT:
                    return "\n\n".join(chunks)[:DOC_LIMIT]
                break  # one passage per file per term
    return "\n\n".join(chunks)[:DOC_LIMIT]


def test_example(qualname, tests_dir="tests"):
    """Imports and the first use of the class in the existing tests."""
    parts = qualname.split(".")
    term = parts[-2] if len(parts) >= 2 else parts[-1]
    pattern = re.compile(r"\b" + re.escape(term) + r"\b")
    for path in sorted(Path(tests_dir).rglob("test_*.py")):
        try:
            lines = path.read_text(errors="replace").splitlines()
        except OSError:
            continue
        hits = [i for i, line in enumerate(lines) if pattern.search(line) and "import" not in line]
        if not hits:
            continue
        imports = [line for line in lines[:30] if line.startswith(("import ", "from "))]
        start = max(0, hits[0] - 3)
        body = lines[start:start + 25]
        text = f"[{path.name}]\n" + "\n".join(imports) + "\n...\n" + "\n".join(body)
        return text[:EXAMPLE_LIMIT]
    return ""


def context(package, file, qualname):
    path = Path(file)
    text = path.read_text()
    tree = ast.parse(text)
    node, cls = find_node(tree, qualname)
    source = (ast.get_source_segment(text, node) or "") if node is not None else ""
    return {
        "qualname": qualname,
        "file": file,
        "source": source[:SOURCE_LIMIT],
        "class_info": class_info(text, cls),
        "docs": doc_passages(qualname, ["README.rst", "README.md", "docs"]),
        "example": test_example(qualname),
    }


def coverage(package, test_file):
    """Lines of the package executed when running one test file (Python 3.12+)."""
    import os
    sys.path.insert(0, os.getcwd())
    import pytest
    root = os.path.realpath(package) + os.sep
    executed = set()
    monitoring = getattr(sys, "monitoring", None)
    if monitoring is None:
        return None
    tool = monitoring.COVERAGE_ID

    def on_line(code, line):
        path = os.path.realpath(code.co_filename)
        if path.startswith(root):
            executed.add(f"{os.path.relpath(path, os.getcwd())}:{line}")
        return monitoring.DISABLE

    monitoring.use_tool_id(tool, "focus")
    monitoring.register_callback(tool, monitoring.events.LINE, on_line)
    monitoring.set_events(tool, monitoring.events.LINE)
    devnull = os.open(os.devnull, os.O_WRONLY)
    saved = os.dup(1), os.dup(2)
    os.dup2(devnull, 1)
    os.dup2(devnull, 2)
    try:
        pytest.main(["-q", "-p", "no:cacheprovider", "-o", "addopts=", test_file])
    finally:
        os.dup2(saved[0], 1)
        os.dup2(saved[1], 2)
        monitoring.set_events(tool, 0)
    return sorted(executed)


def conditions(file, qualname, lines):
    """For each line, the branch conditions (if/elif/else/loops/except) that lead to it."""
    text = Path(file).read_text()
    source = text.splitlines()
    node, _cls = find_node(ast.parse(text), qualname)
    result = {}
    if node is None:
        return result

    def header(n):
        return source[n.lineno - 1].strip()

    def walk(n, path, line):
        for field in ("body", "orelse", "handlers", "finalbody"):
            for child in getattr(n, field, []) or []:
                first = getattr(child, "lineno", None)
                last = getattr(child, "end_lineno", None)
                if first is None or not (first <= line <= last):
                    continue
                step = list(path)
                if isinstance(n, (ast.If, ast.For, ast.While, ast.With, ast.Try)) and field == "body":
                    step.append(header(n))
                elif isinstance(n, ast.If) and field == "orelse":
                    if not (len(n.orelse) == 1 and isinstance(n.orelse[0], ast.If)):
                        step.append(f"else of `{header(n)}` (that condition is false)")
                elif isinstance(n, (ast.For, ast.While)) and field == "orelse":
                    step.append(f"else of `{header(n)}`")
                elif isinstance(child, ast.ExceptHandler):
                    step.append(header(child))
                return walk(child, step, line) if child.lineno != line else step
        return path

    for line in lines:
        result[str(line)] = walk(node, [], line)
    return result


def private_helpers(package, tests_dir="tests"):
    """Private methods the project's own tests call (e.g. a self-check), with call counts."""
    import collections
    defined = set()
    for path in Path(package).rglob("*.py"):
        try:
            tree = ast.parse(path.read_text())
        except SyntaxError:
            continue
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) \
                    and node.name.startswith("_") and not node.name.startswith("__"):
                defined.add(node.name)
    used = collections.Counter()
    for path in Path(tests_dir).rglob("*.py"):
        try:
            tree = ast.parse(path.read_text())
        except SyntaxError:
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) \
                    and node.func.attr in defined:
                used[node.func.attr] += 1
    return [name for name, count in used.most_common(6) if count >= 3]


def list_functions(package):
    """Public functions and methods (plus common dunders) in source order."""
    keep_dunders = {"__init__", "__getitem__", "__setitem__", "__delitem__", "__contains__",
                    "__iter__", "__len__", "__eq__", "__add__"}
    found = []
    for path in sorted(Path(package).rglob("*.py")):
        try:
            tree = ast.parse(path.read_text())
        except SyntaxError:
            continue
        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and not node.name.startswith("_"):
                found.append({"file": str(path), "qualname": node.name})
            elif isinstance(node, ast.ClassDef) and not node.name.startswith("_"):
                for m in node.body:
                    if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef)) and (
                            not m.name.startswith("_") or m.name in keep_dunders):
                        found.append({"file": str(path), "qualname": f"{node.name}.{m.name}"})
    return found


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "helpers":
        print(json.dumps(private_helpers(sys.argv[2])))
    elif len(sys.argv) == 4 and sys.argv[1] == "coverage":
        print(json.dumps(coverage(sys.argv[2], sys.argv[3])))
    elif len(sys.argv) == 5 and sys.argv[1] == "conditions":
        print(json.dumps(conditions(sys.argv[2], sys.argv[3],
                                    [int(x) for x in sys.argv[4].split(",") if x])))
    elif len(sys.argv) == 3 and sys.argv[1] == "list":
        print(json.dumps(list_functions(sys.argv[2])))
    elif len(sys.argv) == 5 and sys.argv[1] == "context":
        print(json.dumps(context(sys.argv[2], sys.argv[3], sys.argv[4])))
    else:
        print(__doc__)
