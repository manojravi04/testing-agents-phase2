"""Equivalence partitioning and boundary value analysis for integer ranges."""


def _validate_boundaries(lower, upper):
    if lower is None and upper is None:
        raise ValueError("At least one boundary must be provided.")

    for value in (lower, upper):
        if value is not None and type(value) is not int:
            raise TypeError("Boundaries must be integers.")

    if lower is not None and upper is not None and lower > upper:
        raise ValueError("Lower boundary cannot exceed upper boundary.")


def _is_valid(value, lower, upper):
    """Check validity against the supplied inclusive integer range."""
    return (
        (lower is None or value >= lower)
        and (upper is None or value <= upper)
    )


def generate_boundary_cases(lower=None, upper=None):
    """Generate integer candidates immediately around inclusive boundaries."""
    _validate_boundaries(lower, upper)

    cases = {}

    def add_case(value, position):
        if value not in cases:
            cases[value] = {
                "value": value,
                "positions": [],
                "expected_valid": _is_valid(value, lower, upper),
            }

        if position not in cases[value]["positions"]:
            cases[value]["positions"].append(position)

    if lower is not None:
        add_case(lower - 1, "below_lower")
        add_case(lower, "at_lower")
        add_case(lower + 1, "above_lower")

    if upper is not None:
        add_case(upper - 1, "below_upper")
        add_case(upper, "at_upper")
        add_case(upper + 1, "above_upper")

    return [cases[value] for value in sorted(cases)]


def generate_boundary_values(lower=None, upper=None):
    """Return only candidate values, for backward compatibility."""
    return [
        case["value"]
        for case in generate_boundary_cases(lower, upper)
    ]


def generate_equivalence_partitions(lower=None, upper=None):
    """
    Describe integer equivalence classes around an inclusive range.

    expected_valid refers only to membership in the supplied range,
    not acceptance by an entire API.
    """
    _validate_boundaries(lower, upper)

    partitions = []

    if lower is not None:
        partitions.append({
            "name": "below_lower",
            "minimum": None,
            "maximum": lower - 1,
            "representative": lower - 1,
            "expected_valid": False,
        })

    partitions.append({
        "name": "within_range",
        "minimum": lower,
        "maximum": upper,
        "representative": (
            lower if lower is not None
            else upper if upper is not None
            else None
        ),
        "expected_valid": True,
    })

    if upper is not None:
        partitions.append({
            "name": "above_upper",
            "minimum": upper + 1,
            "maximum": None,
            "representative": upper + 1,
            "expected_valid": False,
        })

    return partitions
