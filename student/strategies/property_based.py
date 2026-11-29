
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


# Strategies are deliberately limited to types compatible with the
# available property assertions. Float strategies exclude NaN and infinity
# because they can make ordering comparisons unreliable.
HYPOTHESIS_STRATEGIES = {
    "list[int]": "st.lists(st.integers())",
    "list[str]": "st.lists(st.text())",
    "list[float]": (
        "st.lists(st.floats(allow_nan=False, allow_infinity=False))"
    ),
    "tuple[int,...]": "st.lists(st.integers()).map(tuple)",
    "tuple[str,...]": "st.lists(st.text()).map(tuple)",
    "str": "st.text()",
}


def normalize_annotation(annotation):
    """Normalize common Python collection annotation spellings."""
    if not isinstance(annotation, str):
        return None

    annotation = annotation.replace("typing.", "").replace(" ", "")
    annotation = annotation.replace("List[", "list[")
    annotation = annotation.replace("Tuple[", "tuple[")

    return annotation


def select_properties(features):
    """
    Select properties explicitly supported by specification features.

    A property is selected only when its corresponding feature flag is
    enabled. Static code patterns alone should not establish a behavioural
    contract.
    """
    if not isinstance(features, dict):
        return []

    selected = []

    for name, template in PROPERTY_TEMPLATES.items():
        if features.get(name) is True:
            selected.append({
                "name": name,
                "description": template["description"],
                "property": template["assertion"],
            })

    return selected


def build_hypothesis_test(
    module_name,
    function_name,
    property_name,
    input_type="list[int]",
):
    """
    Build a Hypothesis test for a supported function and input annotation.

    The caller must check that the target function accepts exactly one
    compatible positional argument and that the selected property is
    justified by its documented behaviour.
    """
    if not isinstance(module_name, str) or not re.fullmatch(
        r"[A-Za-z_]\w*(\.[A-Za-z_]\w*)*",
        module_name,
    ):
        raise ValueError("Invalid module name.")

    if not isinstance(function_name, str) or not re.fullmatch(
        r"[A-Za-z_]\w*",
        function_name,
    ):
        raise ValueError("Invalid function name.")

    if not isinstance(property_name, str):
        raise ValueError("Property name must be a string.")

    if property_name not in PROPERTY_TEMPLATES:
        raise ValueError(f"Unsupported property: {property_name}")

    input_type = normalize_annotation(input_type)
    strategy = HYPOTHESIS_STRATEGIES.get(input_type)

    if strategy is None:
        raise ValueError(
            f"Unsupported Hypothesis input type: {input_type}"
        )

    assertion = PROPERTY_TEMPLATES[property_name]["assertion"]

    return f'''from hypothesis import given, strategies as st
from {module_name} import {function_name}


@given({strategy})
def test_{function_name}_{property_name}(values):
    result = {function_name}(values)
    {assertion}
'''
