
"""Build assertions and test helpers for documented metamorphic relations."""

import re


RELATIONS = {
    "idempotence": {
        "description": (
            "Applying an operation twice has the same effect "
            "as applying it once."
        ),
        "assertion": "assert once_result == twice_result",
    },
    "round_trip": {
        "description": (
            "Applying an operation and its documented inverse "
            "restores the original value."
        ),
        "assertion": "assert restored == original",
    },
    "length_preserved": {
        "description": "An operation preserves collection length.",
        "assertion": "assert len(after) == len(before)",
    },
    "monotonicity": {
        "description": (
            "An operation preserves ordering: x1 <= x2 implies "
            "f(x1) <= f(x2)."
        ),
        "assertion": "assert result_first <= result_second",
    },
}


def get_applicable_relations(features):
    """Return only explicitly enabled metamorphic relationships."""
    if not isinstance(features, dict):
        return []

    return [
        {
            "name": name,
            "description": relation["description"],
            "assertion": relation["assertion"],
        }
        for name, relation in RELATIONS.items()
        if features.get(name) is True
    ]


def _validate_expression(expression):
    """Accept simple Python variable names, not arbitrary source code."""
    if not isinstance(expression, str) or not re.fullmatch(
        r"[A-Za-z_]\w*",
        expression,
    ):
        raise ValueError(
            "Expressions must be simple Python variable names."
        )


def build_assertion(relation_name, before, after):
    """Build an assertion using validated variable names."""
    if not isinstance(relation_name, str) or relation_name not in RELATIONS:
        raise ValueError(f"Unknown relation: {relation_name}")

    _validate_expression(before)
    _validate_expression(after)

    templates = {
        "idempotence": f"assert {before} == {after}",
        "round_trip": f"assert {before} == {after}",
        "length_preserved": f"assert len({before}) == len({after})",
        "monotonicity": f"assert {before} <= {after}",
    }

    return templates[relation_name]


def build_idempotence_assertion(once_result, twice_result):
    """Compare results from one and two applications of an operation."""
    _validate_expression(once_result)
    _validate_expression(twice_result)
    return f"assert {once_result} == {twice_result}"


def build_round_trip_assertion(original, restored):
    """Compare an original value with its restored value."""
    _validate_expression(original)
    _validate_expression(restored)
    return f"assert {original} == {restored}"


def build_length_preserved_assertion(before, after):
    """Compare the lengths of the original and transformed values."""
    _validate_expression(before)
    _validate_expression(after)
    return f"assert len({before}) == len({after})"


def build_monotonicity_assertion(result_first, result_second):
    """Check that the outputs preserve the order of two inputs."""
    _validate_expression(result_first)
    _validate_expression(result_second)
    return f"assert {result_first} <= {result_second}"
