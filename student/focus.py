"""focus: collect what the model needs to test one function, and nothing more.

Run from the project workspace (agent.py calls it; it is not a tool for the model):

    python focus.py context <package> <file> <qualname>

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
    if len(sys.argv) == 3 and sys.argv[1] == "list":
        print(json.dumps(list_functions(sys.argv[2])))
    elif len(sys.argv) == 5 and sys.argv[1] == "context":
        print(json.dumps(context(sys.argv[2], sys.argv[3], sys.argv[4])))
    else:
        print(__doc__)
