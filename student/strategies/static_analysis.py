"""Identify code patterns that suggest useful testing priorities."""

import ast


class FunctionAnalyzer(ast.NodeVisitor):
    """Collect patterns from one function without entering nested scopes."""

    def __init__(self):
        self.patterns = set()

    def visit_FunctionDef(self, node):
        # Do not include nested function bodies in the parent function.
        return

    visit_AsyncFunctionDef = visit_FunctionDef

    def visit_ClassDef(self, node):
        # Methods belong to the class, not the enclosing function.
        return

    def visit_If(self, node):
        self.patterns.add("conditional_branches")
        self.generic_visit(node)

    visit_IfExp = visit_If
    visit_Match = visit_If

    def visit_For(self, node):
        self.patterns.add("loops")
        self.generic_visit(node)

    visit_AsyncFor = visit_For
    visit_While = visit_For

    def visit_Try(self, node):
        self.patterns.add("exception_handling")
        self.generic_visit(node)

    visit_TryStar = visit_Try

    def visit_Compare(self, node):
        self.patterns.add("comparisons")
        self.generic_visit(node)

    def visit_BinOp(self, node):
        self.patterns.add("arithmetic")
        self.generic_visit(node)

    def visit_AugAssign(self, node):
        self.patterns.add("augmented_arithmetic")
        self.patterns.add("arithmetic")

        if isinstance(node.target, (ast.Attribute, ast.Subscript)):
            self.patterns.add("state_changes")

        self.generic_visit(node)

    def visit_UnaryOp(self, node):
        self.patterns.add("arithmetic")
        self.generic_visit(node)

    def visit_Subscript(self, node):
        self.patterns.add("indexing")
        self.generic_visit(node)

    def visit_Attribute(self, node):
        # Attribute assignment can indicate object state mutation.
        self.generic_visit(node)

    def visit_Assign(self, node):
        if any(
            isinstance(target, (ast.Attribute, ast.Subscript))
            for target in node.targets
        ):
            self.patterns.add("state_changes")
        self.generic_visit(node)

    def visit_AnnAssign(self, node):
        if isinstance(node.target, (ast.Attribute, ast.Subscript)):
            self.patterns.add("state_changes")
        self.generic_visit(node)

    def visit_Delete(self, node):
        if any(
            isinstance(target, (ast.Attribute, ast.Subscript))
            for target in node.targets
        ):
            self.patterns.add("state_changes")
        self.generic_visit(node)

    def visit_Raise(self, node):
        self.patterns.add("explicit_exceptions")
        self.generic_visit(node)

    def visit_Return(self, node):
        self.patterns.add("returns")
        self.generic_visit(node)

    def visit_List(self, node):
        self.patterns.add("collections")
        self.generic_visit(node)

    def visit_Set(self, node):
        self.patterns.add("collections")
        self.generic_visit(node)

    def visit_Dict(self, node):
        self.patterns.add("collections")
        self.generic_visit(node)


GUIDANCE = {
    "conditional_branches":
        "Test each documented branch and its boundary conditions.",
    "loops":
        "Test empty, single-item, and multiple-item inputs where applicable.",
    "exception_handling":
        "Test documented exception conditions and recovery behaviour.",
    "comparisons":
        "Test values equal to, below, and above documented comparison limits.",
    "arithmetic":
        "Test numeric boundaries and documented rounding or overflow behaviour.",
    "augmented_arithmetic":
        "Test documented behaviour of in-place arithmetic operations.",
    "indexing":
        "Test empty collections and documented index boundaries.",
    "state_changes":
        "Test object state before and after operations, including repeated operations.",
    "explicit_exceptions":
        "Verify documented invalid inputs raise the expected exceptions.",
    "returns":
        "Test documented return values and return types.",
    "collections":
        "Test documented collection behaviour, including empty and duplicate inputs.",
}


def _normalized_features(patterns):
    """Translate detected syntax patterns into shared strategy feature names."""
    return {
        "comparisons": "comparisons" in patterns,
        "conditionals": "conditional_branches" in patterns,
        "arithmetic": "arithmetic" in patterns,
        "returns": "returns" in patterns,
        "exceptions": bool(
            {"exception_handling", "explicit_exceptions"} & patterns
        ),
        "collections": "collections" in patterns,
        "indexing": "indexing" in patterns,
        "loops": "loops" in patterns,
        "stateful": "state_changes" in patterns,
    }

def _parameter_metadata(node):
    """Extract parameter names, kinds, annotations, and defaults."""
    args = node.args
    positional = list(args.posonlyargs) + list(args.args)
    default_start = len(positional) - len(args.defaults)

    parameters = []

    for index, argument in enumerate(positional):
        default = args.defaults[index - default_start] if index >= default_start else None
        parameters.append({
            "name": argument.arg,
            "kind": (
                "positional_only"
                if index < len(args.posonlyargs)
                else "positional_or_keyword"
            ),
            "annotation": (
                ast.unparse(argument.annotation)
                if argument.annotation else None
            ),
            "has_default": default is not None,
        })

    if args.vararg:
        parameters.append({
            "name": args.vararg.arg,
            "kind": "var_positional",
            "annotation": (
                ast.unparse(args.vararg.annotation)
                if args.vararg.annotation else None
            ),
            "has_default": False,
        })

    for argument, default in zip(args.kwonlyargs, args.kw_defaults):
        parameters.append({
            "name": argument.arg,
            "kind": "keyword_only",
            "annotation": (
                ast.unparse(argument.annotation)
                if argument.annotation else None
            ),
            "has_default": default is not None,
        })

    if args.kwarg:
        parameters.append({
            "name": args.kwarg.arg,
            "kind": "var_keyword",
            "annotation": (
                ast.unparse(args.kwarg.annotation)
                if args.kwarg.annotation else None
            ),
            "has_default": False,
        })

    return parameters

def analyze_source(source):
    """Analyze Python source and suggest tests for potentially risky patterns."""
    try:
        tree = ast.parse(source)
    except SyntaxError as error:
        return {
            "valid_python": False,
            "error": str(error),
            "functions": [],
            "features": {},
        }

    results = []
    all_patterns = set()

    class ModuleFunctionFinder(ast.NodeVisitor):
        """Find functions and preserve their API signature metadata."""

        def __init__(self):
            self.class_depth = 0
            self.class_names = []
            self.class_nodes = []
            self.function_depth = 0

        def visit_FunctionDef(self, node):
            analyzer = FunctionAnalyzer()
            for statement in node.body:
                analyzer.visit(statement)

            patterns = analyzer.patterns
            all_patterns.update(patterns)

            owner = self.class_nodes[-1] if (
                self.class_nodes and self.function_depth == 0
            ) else None
            constructor = next(
                (
                    method for method in owner.body
                    if isinstance(method, (ast.FunctionDef, ast.AsyncFunctionDef))
                    and method.name == "__init__"
                ),
                None,
            ) if owner is not None else None

            results.append({
                "function": node.name,
                "line": node.lineno,
                "patterns": sorted(patterns),
                "suggestions": [
                    {
                        "pattern": pattern,
                        "recommendation": GUIDANCE[pattern],
                    }
                    for pattern in sorted(patterns)
                ],
                "features": _normalized_features(patterns),
                "parameters": _parameter_metadata(node),
                "return_annotation": (
                    ast.unparse(node.returns)
                    if node.returns else None
                ),
                "signature": ast.unparse(node.args),
                "class_bases": (
                    [ast.unparse(base) for base in owner.bases]
                    if owner is not None else []
                ),
                "class_docstring": (
                    ast.get_docstring(owner) if owner is not None else None
                ),
                "constructor_parameters": (
                    _parameter_metadata(constructor)
                    if constructor is not None else []
                ),
                "is_method": (
                    bool(self.class_names) and self.function_depth == 0
                ),
                "class_name": (
                    self.class_names[-1]
                    if self.class_names and self.function_depth == 0
                    else None
                ),
            })

            self.function_depth += 1
            for statement in node.body:
                if isinstance(
                    statement,
                    (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef),
                ):
                    self.visit(statement)
            self.function_depth -= 1

        visit_AsyncFunctionDef = visit_FunctionDef

        def visit_ClassDef(self, node):
            self.class_depth += 1
            self.class_names.append(node.name)
            self.class_nodes.append(node)
            for statement in node.body:
                self.visit(statement)
            self.class_names.pop()
            self.class_nodes.pop()
            self.class_depth -= 1

    ModuleFunctionFinder().visit(tree)

    return {
        "valid_python": True,
        "functions": results,
        "features": _normalized_features(all_patterns),
    }
