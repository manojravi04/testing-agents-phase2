"""Build assertions for documented metamorphic testing relations."""

import re


RELATIONS = {
    "idempotence": {
        "description": "Applying an operation twice has the same effect as applying it once.",
        "assertion": "assert once_result == twice_result",
    },
    "round_trip": {
        "description": "Applying an operation and its documented inverse restores the original value.",
        "assertion": "assert restored == original",
    },
    "length_preserved": {
        "description": "An operation preserves the length of a collection.",
        "assertion": "assert len(after) == len(before)",
    },
    "monotonicity": {
        "description": "A documented operation does not decrease a value.",
        "assertion": "assert after >= before",
    },
}


def get_applicable_relations(features):
    """Return only relations explicitly supported by documented behaviour."""
    return [
        {
            "name": name,
            "description": relation["description"],
            "assertion": relation["assertion"],
        }
        for name, relation in RELATIONS.items()
        if features.get(name, False)
    ]


def _validate_expression(expression):
    """Accept simple Python variable names, not arbitrary source code."""
    if not isinstance(expression, str) or not re.fullmatch(
        r"[A-Za-z_]\w*", expression
    ):
        raise ValueError("Expressions must be simple Python variable names.")


def build_assertion(relation_name, before, after):
    """Build an assertion using the variables supplied by the test generator."""
    if relation_name not in RELATIONS:
        raise ValueError(f"Unknown relation: {relation_name}")

    _validate_expression(before)
    _validate_expression(after)

    templates = {
        "idempotence": f"assert {before} == {after}",
        "round_trip": f"assert {before} == {after}",
        "length_preserved": f"assert len({before}) == len({after})",
        "monotonicity": f"assert {after} >= {before}",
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
