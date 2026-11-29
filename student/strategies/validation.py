
"""Preliminary AST validation for generated pytest tests.

This is an early safety and structure filter. The supplied check_tests
script remains authoritative for evaluator-aligned source-access checks.
"""

import ast


FORBIDDEN_IMPORTS = {
    "os",
    "sys",
    "inspect",
    "pathlib",
    "importlib",
    "io",
    "subprocess",
    "builtins",
    "ctypes",
    "marshal",
    "pickle",
    "shelve",
    "runpy",
    "pkgutil",
    "importlib_metadata",
}

FORBIDDEN_CALLS = {
    "open",
    "exec",
    "eval",
    "compile",
    "__import__",
}

# These are source/introspection attributes, not normal pytest attributes.
FORBIDDEN_ATTRIBUTES = {
    "__file__",
    "__code__",
    "__dict__",
    "__globals__",
    "__builtins__",
    "__loader__",
    "__spec__",
    "f_globals",
    "f_locals",
    "f_code",
    "co_code",
    "co_consts",
    "co_names",
}

# Names that can be aliases for prohibited built-in calls.
SENSITIVE_BUILTINS = {
    "open",
    "exec",
    "eval",
    "compile",
    "__import__",
}


def _root_module(module_name):
    """Return the root of a dotted module name."""
    return module_name.split(".", 1)[0] if module_name else ""


def _is_string_constant(node, values):
    return (
        isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and node.value in values
    )


def _call_name(node):
    """Return a simple name for a call target, where possible."""
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    return None


def validate_test_source(source):
    """Return (accepted, problems) for one generated pytest source string."""
    if not isinstance(source, str):
        return False, ["Test source must be a string."]

    try:
        tree = ast.parse(source)
    except (SyntaxError, ValueError, TypeError) as error:
        return False, [f"Syntax error: {error}"]

    problems = []

    test_functions = [
        node
        for node in ast.walk(tree)
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        and node.name.startswith("test")
    ]

    if not test_functions:
        problems.append("No test functions found.")

    # Track aliases so `import os as x` and `from builtins import open as x`
    # cannot bypass the straightforward name checks.
    forbidden_module_aliases = set()
    forbidden_call_aliases = set()
    pytest_module_aliases = set()
    pytest_raises_aliases = set()

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = _root_module(alias.name)
                if root in FORBIDDEN_IMPORTS:
                    problems.append(f"Forbidden import: {alias.name}")
                    forbidden_module_aliases.add(alias.asname or root)

                if alias.name == "pytest":
                    pytest_module_aliases.add(alias.asname or "pytest")

        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            root = _root_module(module)

            if node.level > 0:
                problems.append(
                    "Relative imports are not allowed in generated tests."
                )

            if root in FORBIDDEN_IMPORTS:
                problems.append(f"Forbidden import: {module}")

            if module == "pytest":
                for alias in node.names:
                    if alias.name == "raises":
                        pytest_raises_aliases.add(alias.asname or "raises")

            if module == "builtins":
                for alias in node.names:
                    if alias.name in SENSITIVE_BUILTINS:
                        problems.append(
                            f"Forbidden built-in import: {alias.name}"
                        )
                        forbidden_call_aliases.add(
                            alias.asname or alias.name
                        )

            if alias_is_star_import(node):
                problems.append("Wildcard imports are not allowed.")

        elif isinstance(node, ast.Attribute):
            if node.attr in FORBIDDEN_ATTRIBUTES:
                problems.append(
                    f"Forbidden source/introspection attribute: {node.attr}"
                )

            if (
                isinstance(node.value, ast.Name)
                and node.value.id in forbidden_module_aliases
            ):
                problems.append(
                    f"Access through forbidden module alias: {node.value.id}"
                )

        elif isinstance(node, ast.Call):
            name = _call_name(node.func)

            if name in FORBIDDEN_CALLS or name in forbidden_call_aliases:
                problems.append(f"Forbidden call: {name}")

            # Catch getattr(obj, "__file__"), including aliased getattr.
            if name == "getattr" and len(node.args) >= 2:
                if _is_string_constant(
                    node.args[1], FORBIDDEN_ATTRIBUTES
                ):
                    problems.append(
                        "Potential prohibited introspection via getattr."
                    )

            # Catch getattr built-in imported under another name.
            if name == "getattr" and len(node.args) >= 2:
                if isinstance(node.args[1], ast.Constant) and isinstance(
                    node.args[1].value, str
                ):
                    if node.args[1].value.startswith("__"):
                        problems.append(
                            "Potential dunder introspection via getattr."
                        )

    # Check every test function individually. This mirrors the important
    # assertion expectations of the supplied checker while allowing pytest.
    for function in test_functions:
        has_assertion = False

        for node in ast.walk(function):
            if isinstance(node, ast.Assert):
                has_assertion = True
                break

            if isinstance(node, ast.With):
                for item in node.items:
                    expression = ast.unparse(item.context_expr)
                    if "raises" in expression:
                        has_assertion = True
                        break

            if isinstance(node, ast.Call):
                called = ast.unparse(node.func)

                if "assert" in called:
                    has_assertion = True
                    break

                if (
                    isinstance(node.func, ast.Name)
                    and node.func.id in pytest_raises_aliases
                ):
                    has_assertion = True
                    break

                if (
                    isinstance(node.func, ast.Attribute)
                    and node.func.attr == "raises"
                    and isinstance(node.func.value, ast.Name)
                    and node.func.value.id in pytest_module_aliases
                ):
                    has_assertion = True
                    break

        if not has_assertion:
            problems.append(
                f"{function.name} has no recognized assertion."
            )

    # Deduplicate while preserving order.
    problems = list(dict.fromkeys(problems))
    return not problems, problems


def alias_is_star_import(node):
    """Return whether an ImportFrom statement uses a wildcard."""
    return any(alias.name == "*" for alias in node.names)
