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

DOC_LIMIT = 3200
INTRO_LIMIT = 1000  # a section's opening paragraphs often state rules shared by all its entries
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


_UNDERLINE = re.compile(r"^([=\-~^*+#\"'`:.])\1{2,}\s*$")


def _heading_at(lines, j):
    """The heading title if line j is a section heading (reST underlined, or Markdown #)."""
    raw = lines[j]
    text = raw.strip()
    if raw[:1].isspace():
        return None  # indented: inside a code block or directive body
    if re.match(r"#{1,6} ", raw):
        return text.lstrip("#").strip() or None
    if text and not _UNDERLINE.match(text) and j + 1 < len(lines):
        under = lines[j + 1].strip()
        if _UNDERLINE.match(under) and len(under) >= max(3, len(text) - 2):
            return text
    return None


def section_intro(lines, before):
    """(heading line, title, text) of the opening paragraphs of the section that contains
    line `before`, when they lie outside the passage itself; None otherwise."""
    for j in range(min(before, len(lines) - 1), -1, -1):
        title = _heading_at(lines, j)
        if title is None:
            continue
        k = j + 1
        while k < len(lines) and (_UNDERLINE.match(lines[k].strip()) or not lines[k].strip()):
            k += 1
        body = []
        while k < len(lines) and k < before:
            line = lines[k]
            if _heading_at(lines, k) is not None:
                break
            if line.startswith(".. ") and not line.startswith((".. note", ".. warning",
                                                               ".. module", ".. currentmodule")):
                break  # the first entry (function/class directive) ends the introduction
            if not line.startswith(".. module") and not line.startswith(".. currentmodule"):
                body.append(line)
            k += 1
        text = "\n".join(body).strip()
        if len(text) < 80:
            return None
        return (j, title, text[:INTRO_LIMIT])
    return None


DEFINES = re.compile(r"^\s*(\.\. (auto)?(class|function|method|decorator|attribute|data|exception)::"
                     r"|#{1,6}\s|def\s|class\s)")


def _find_passage(lines, pattern, start=0):
    """Index of the line that documents the term (a definition directive or heading), else the
    first line that mentions it; and whether it is a definition. Searches from `start`."""
    first = None
    for i in range(start, len(lines)):
        line = lines[i]
        if not pattern.search(line):
            continue
        if DEFINES.match(line) or _heading_at(lines, i) is not None:
            return i, True
        if first is None:
            first = i
    return first, False


def doc_passages(qualname, roots):
    """Passages of the documentation that document the class or the method, each preceded by
    the opening paragraphs of its section (where shared rules such as defaults are stated)."""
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
    texts = {}
    for path in files:
        try:
            texts[path] = path.read_text(errors="replace").splitlines()
        except OSError:
            pass
    owner = parts[-2] if len(parts) >= 2 and not parts[-2].startswith("_") else None
    chunks, used, seen, total = [], set(), set(), 0
    for term in terms:
        pattern = re.compile(r"\b" + re.escape(term) + r"\b")
        for path, lines in texts.items():
            begin = 0
            if owner and term == name:
                # a method: look for it after its class's own documentation, not another class's
                at, defined = _find_passage(lines, re.compile(r"\b" + re.escape(owner) + r"\b"))
                if at is not None and defined:
                    begin = at
            i, is_definition = _find_passage(lines, pattern, begin)
            if i is None:
                continue
            start, end = max(0, i - 2), min(len(lines), i + 14)
            key = (str(path), start // 10)
            if key in used:
                continue
            used.add(key)
            if is_definition:
                intro = section_intro(lines, start)
                if intro and (str(path), intro[0]) not in used:
                    used.add((str(path), intro[0]))
                    chunks.append(f"[{path.name}, introduction of the section \"{intro[1]}\"]\n{intro[2]}")
                    total += len(chunks[-1])
            chunk = f"[{path.name}]\n" + "\n".join(lines[start:end]).strip()
            if chunk in seen:
                continue
            seen.add(chunk)
            chunks.append(chunk)
            total += len(chunk)
            if total > DOC_LIMIT:
                return "\n\n".join(chunks)[:DOC_LIMIT]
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


def inner_functions(file, qualname):
    """Functions defined inside `qualname` (e.g. the wrappers a decorator builds), each with its
    line range and the branch conditions under which that version is the one created."""
    text = Path(file).read_text()
    node, _cls = find_node(ast.parse(text), qualname)
    if node is None:
        return []
    found = []
    for child in ast.walk(node):
        if child is not node and isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
            found.append({"name": child.name, "start": child.lineno, "end": child.end_lineno})
    paths = conditions(file, qualname, [f["start"] for f in found])
    for f in found:
        f["conditions"] = paths.get(str(f["start"]), [])
    return found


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
    elif len(sys.argv) == 4 and sys.argv[1] == "inner":
        print(json.dumps(inner_functions(sys.argv[2], sys.argv[3])))
    elif len(sys.argv) == 3 and sys.argv[1] == "list":
        print(json.dumps(list_functions(sys.argv[2])))
    elif len(sys.argv) == 5 and sys.argv[1] == "context":
        print(json.dumps(context(sys.argv[2], sys.argv[3], sys.argv[4])))
    else:
        print(__doc__)
