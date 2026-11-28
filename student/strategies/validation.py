"""Preliminary validation for generated pytest tests."""

import ast


FORBIDDEN_IMPORTS = {
    "os", "sys", "inspect", "pathlib",
    "importlib", "io", "subprocess",
}

FORBIDDEN_CALLS = {
    "open", "exec", "eval", "__import__",
}

FORBIDDEN_ATTRIBUTES = {
    "__file__", "__code__",
}


def validate_test_source(source):
    """Check test syntax, assertions, and prohibited source access."""
    if not isinstance(source, str):
        return False, ["Test source must be a string."]

    try:
        tree = ast.parse(source)
    except SyntaxError as error:
        return False, [f"Syntax error: {error}"]

    problems = []
    test_functions = [
        node for node in ast.walk(tree)
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        and node.name.startswith("test")
    ]

    if not test_functions:
        problems.append("No test functions found.")

    imported_pytest = False
    imported_raises = False

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in FORBIDDEN_IMPORTS:
                    problems.append(f"Forbidden import: {alias.name}")
                if alias.name == "pytest":
                    imported_pytest = True

        elif isinstance(node, ast.ImportFrom):
            if node.module:
                root = node.module.split(".")[0]
                if root in FORBIDDEN_IMPORTS:
                    problems.append(f"Forbidden import: {node.module}")
                if node.module == "pytest":
                    imported_raises |= any(
                        alias.name == "raises" for alias in node.names
                    )

        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in FORBIDDEN_CALLS:
                    problems.append(f"Forbidden call: {node.func.id}")

                if node.func.id == "getattr":
                    if any(
                        isinstance(arg, ast.Constant)
                        and arg.value in FORBIDDEN_ATTRIBUTES
                        for arg in node.args
                    ):
                        problems.append(
                            "Potential prohibited introspection via getattr."
                        )

            elif isinstance(node.func, ast.Attribute):
                if node.func.attr in FORBIDDEN_CALLS:
                    problems.append(f"Forbidden call: {node.func.attr}")

                if node.func.attr == "getattr":
                    if any(
                        isinstance(arg, ast.Constant)
                        and arg.value in FORBIDDEN_ATTRIBUTES
                        for arg in node.args
                    ):
                        problems.append(
                            "Potential prohibited introspection via getattr."
                        )

        elif isinstance(node, ast.Attribute):
            if node.attr in FORBIDDEN_ATTRIBUTES:
                problems.append(f"Forbidden attribute: {node.attr}")

    for function in test_functions:
        has_assertion = any(
            isinstance(node, ast.Assert)
            or (
                isinstance(node, ast.Call)
                and (
                    (
                        isinstance(node.func, ast.Attribute)
                        and node.func.attr == "raises"
                        and isinstance(node.func.value, ast.Name)
                        and node.func.value.id == "pytest"
                        and imported_pytest
                    )
                    or (
                        isinstance(node.func, ast.Name)
                        and node.func.id == "raises"
                        and imported_raises
                    )
                )
            )
            for node in ast.walk(function)
        )

        if not has_assertion:
            problems.append(f"{function.name} has no recognized assertion.")

    # Remove duplicate messages while preserving their order.
    problems = list(dict.fromkeys(problems))

    return not problems, problems
