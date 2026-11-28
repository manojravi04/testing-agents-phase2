"""Build Hypothesis tests for explicitly documented project properties."""

import re


PROPERTY_TEMPLATES = {
    "sorting": {
        "description": "Sorting produces an ordered sequence.",
        "assertion": (
            "assert all(result[i] <= result[i + 1] "
            "for i in range(len(result) - 1))"
        ),
    },
    "length_preserved": {
        "description": "An operation preserves collection length.",
        "assertion": "assert len(result) == len(values)",
    },
    "uniqueness": {
        "description": "A collection contains no duplicate elements.",
        "assertion": "assert len(result) == len(set(result))",
    },
}


def select_properties(features):
    """Select properties justified by documented project behaviour."""
    return [
        {
            "name": name,
            "description": template["description"],
            "property": template["assertion"],
        }
        for name, template in PROPERTY_TEMPLATES.items()
        if features.get(name, False)
    ]


def build_hypothesis_test(module_name, function_name, property_name):
    """
    Build pytest source using Hypothesis-generated integer lists.

    The caller must establish that the selected property is documented
    for this function and that it accepts a single list argument.
    """
    if not re.fullmatch(r"[A-Za-z_]\w*(\.[A-Za-z_]\w*)*", module_name):
        raise ValueError("Invalid module name.")

    if not re.fullmatch(r"[A-Za-z_]\w*", function_name):
        raise ValueError("Invalid function name.")

    if property_name not in PROPERTY_TEMPLATES:
        raise ValueError(f"Unsupported property: {property_name}")

    assertion = PROPERTY_TEMPLATES[property_name]["assertion"]

    return f'''from hypothesis import given, strategies as st
from {module_name} import {function_name}


@given(st.lists(st.integers()))
def test_{function_name}_{property_name}(values):
    result = {function_name}(values)
    {assertion}
'''
