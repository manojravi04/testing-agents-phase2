
"""Generate safe, strategy-specific candidate pytest source."""

import hashlib
import re

from student.strategies.boundary import generate_boundary_cases
from student.strategies.metamorphic import build_assertion
from student.strategies.property_based import (
    HYPOTHESIS_STRATEGIES,
    build_hypothesis_test,
    normalize_annotation,
)
from student.strategies.validation import validate_test_source


ALLOWED_EXCEPTIONS = {
    "ValueError",
    "TypeError",
    "IndexError",
    "OverflowError",
    "KeyError",
}

COLLECTION_TYPES = {
    "list[int]", "list[str]", "list[float]",
    "tuple[int,...]", "tuple[str,...]", "str",
}

NUMERIC_TYPES = {"int", "float"}


def _valid_import_target(item):
    """Only use public, importable module-level functions."""
    module = item.get("module")
    function = item.get("function")

    if item.get("is_method", False):
        return False

    if not isinstance(module, str) or not re.fullmatch(
        r"[A-Za-z_]\w*(\.[A-Za-z_]\w*)*", module
    ):
        return False

    if not isinstance(function, str) or not re.fullmatch(
        r"[A-Za-z]\w*", function
    ):
        return False

    return True


def _single_parameter(item):
    """Return the sole simple positional parameter, or None."""
    parameters = item.get("parameters", [])

    if len(parameters) != 1:
        return None

    parameter = parameters[0]

    if parameter.get("kind") not in {
        "positional_only",
        "positional_or_keyword",
    }:
        return None

    return parameter


def _make_candidate(function, technique, source):
    """Give a generated test a stable filename and content hash."""
    digest = hashlib.sha256(source.encode("utf-8")).hexdigest()[:12]
    safe_name = re.sub(r"\W+", "_", function)

    return {
        "filename": f"test_agent_{safe_name}_{technique}_{digest}.py",
        "function": function,
        "technique": technique,
        "source": source,
        "digest": digest,
    }


def _generate_boundary_candidate(item, parameter):
    """Generate invalid-boundary tests only with documented rejection."""
    features = item.get("features", {})
    lower = features.get("lower")
    upper = features.get("upper")
    exception = features.get("invalid_exception")

    if type(exception) is not str or exception not in ALLOWED_EXCEPTIONS:
        return None

    annotation = normalize_annotation(parameter.get("annotation"))
    if annotation != "int":
        return None

    if lower is None and upper is None:
        return None

    if any(value is not None and type(value) is not int
           for value in (lower, upper)):
        return None

    cases = generate_boundary_cases(lower=lower, upper=upper)
    invalid_values = [
        case["value"] for case in cases
        if not case["expected_valid"]
    ]

    if not invalid_values:
        return None

    module = item["module"]
    function = item["function"]
    values = ", ".join(repr(value) for value in invalid_values)

    source = f'''import pytest
from {module} import {function}


@pytest.mark.parametrize("value", [{values}])
def test_{function}_rejects_documented_invalid_boundaries(value):
    with pytest.raises({exception}):
        {function}(value)
'''

    return _make_candidate(
        function, "boundary_equivalence", source
    )


def _generate_property_candidates(item, parameter):
    """Generate only properties compatible with the annotated argument."""
    annotation = normalize_annotation(parameter.get("annotation"))

    if annotation not in HYPOTHESIS_STRATEGIES:
        return []

    candidates = []

    for prop in item.get("properties", []):
        try:
            source = build_hypothesis_test(
                item["module"],
                item["function"],
                prop["name"],
                input_type=annotation,
            )
        except (ValueError, KeyError):
            continue

        candidates.append(
            _make_candidate(
                item["function"],
                f"property_{prop['name']}",
                source,
            )
        )

    return candidates


def _generate_metamorphic_candidates(item, parameter):
    """Generate only relations compatible with input and return types."""
    annotation = normalize_annotation(parameter.get("annotation"))
    return_type = normalize_annotation(item.get("return_annotation"))

    if not annotation or not return_type:
        return []

    if annotation != return_type:
        return []

    module = item["module"]
    function = item["function"]
    candidates = []

    for relation in item.get("metamorphic_relations", []):
        name = relation.get("name")

        if name == "idempotence":
            if annotation not in HYPOTHESIS_STRATEGIES:
                continue

            source = f'''from hypothesis import given, strategies as st
from {module} import {function}


@given({HYPOTHESIS_STRATEGIES[annotation]})
def test_{function}_idempotence(values):
    once_result = {function}(values)
    twice_result = {function}(once_result)
    {build_assertion("idempotence", "once_result", "twice_result")}
'''

        elif name == "length_preserved":
            if annotation not in COLLECTION_TYPES:
                continue

            source = f'''from hypothesis import given, strategies as st
from {module} import {function}


@given({HYPOTHESIS_STRATEGIES[annotation]})
def test_{function}_length_preserved(values):
    result = {function}(values)
    {build_assertion("length_preserved", "values", "result")}
'''

        elif name == "monotonicity":
            if annotation not in NUMERIC_TYPES:
                continue

            strategy = (
                "st.integers()" if annotation == "int"
                else "st.floats(allow_nan=False, allow_infinity=False)"
            )

            source = f'''from hypothesis import given, strategies as st
from {module} import {function}


@given({strategy})
def test_{function}_monotonicity(value):
    result = {function}(value)
    {build_assertion("monotonicity", "value", "result")}
'''

        else:
            # Round-trip needs a documented inverse operation.
            # We do not invent one.
            continue

        candidates.append(
            _make_candidate(
                function, f"metamorphic_{name}", source
            )
        )

    return candidates


def generate_candidate_tests(plan, max_candidates=50):
    """Dispatch selected workflows and return deduplicated test sources."""
    if type(max_candidates) is not int or max_candidates <= 0:
        return []

    if not isinstance(plan, list):
        return []

    candidates = []
    seen = set()

    for item in plan:
        if len(candidates) >= max_candidates:
            break

        if not _valid_import_target(item):
            continue

        parameter = _single_parameter(item)
        if parameter is None:
            continue

        selected = {
            workflow.get("technique")
            for workflow in item.get("generation_workflows", [])
        }

        generated = []

        # Boundary value analysis and equivalence partitioning share
        # boundary data, so produce one combined candidate rather than
        # duplicate tests.
        if selected & {
            "boundary_value",
            "equivalence_partitioning",
        }:
            candidate = _generate_boundary_candidate(item, parameter)
            if candidate:
                generated.append(candidate)

        if "property_based" in selected:
            generated.extend(
                _generate_property_candidates(item, parameter)
            )

        if "metamorphic" in selected:
            generated.extend(
                _generate_metamorphic_candidates(item, parameter)
            )

        for candidate in generated:
            if len(candidates) >= max_candidates:
                break

            is_valid, problems = validate_test_source(
                candidate.get("source")
            )

            if not is_valid:
                print(
                    "Rejected generated candidate "
                    f"{candidate.get('filename', '<unknown>')}: "
                    + "; ".join(problems)
                )
                continue

            digest = candidate["digest"]

            if digest in seen:
                continue

            seen.add(digest)
            candidates.append(candidate)

    return candidates

