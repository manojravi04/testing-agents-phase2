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
        """Find functions while keeping their analysis scopes separate."""

        def visit_FunctionDef(self, node):
            analyzer = FunctionAnalyzer()
            for statement in node.body:
                analyzer.visit(statement)

            patterns = analyzer.patterns
            all_patterns.update(patterns)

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
            })

            # Search nested definitions separately, not as part of this function.
            for statement in node.body:
                if isinstance(
                    statement,
                    (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef),
                ):
                    self.visit(statement)

        visit_AsyncFunctionDef = visit_FunctionDef

        def visit_ClassDef(self, node):
            for statement in node.body:
                self.visit(statement)

    ModuleFunctionFinder().visit(tree)

    return {
        "valid_python": True,
        "functions": results,
        "features": _normalized_features(all_patterns),
    }
