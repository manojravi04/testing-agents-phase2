
"""Generate boundary-value and equivalence-partition test inputs."""

from numbers import Real


def _validate_boundaries(
    lower=None,
    upper=None,
    lower_inclusive=True,
    upper_inclusive=True,
    step=1,
):
    """Validate documented numeric boundaries and their test step."""
    if lower is None and upper is None:
        raise ValueError("At least one documented boundary is required.")

    for name, value in (("lower", lower), ("upper", upper)):
        if value is not None and (
            isinstance(value, bool) or not isinstance(value, Real)
        ):
            raise TypeError(f"{name} boundary must be numeric.")

    if not isinstance(lower_inclusive, bool):
        raise TypeError("lower_inclusive must be a boolean.")

    if not isinstance(upper_inclusive, bool):
        raise TypeError("upper_inclusive must be a boolean.")

    if (
        isinstance(step, bool)
        or not isinstance(step, Real)
        or step <= 0
    ):
        raise ValueError("Step must be a positive number.")

    if lower is not None and upper is not None and lower > upper:
        raise ValueError("Lower boundary cannot exceed upper boundary.")


def _is_valid(value, lower, upper, lower_inclusive, upper_inclusive):
    """Determine whether a value belongs to the documented interval."""
    lower_ok = (
        lower is None
        or value > lower
        or (value == lower and lower_inclusive)
    )

    upper_ok = (
        upper is None
        or value < upper
        or (value == upper and upper_inclusive)
    )

    return lower_ok and upper_ok


def generate_boundary_cases(
    lower=None,
    upper=None,
    lower_inclusive=True,
    upper_inclusive=True,
    step=1,
):
    """Generate values immediately around documented numeric boundaries."""
    _validate_boundaries(
        lower,
        upper,
        lower_inclusive,
        upper_inclusive,
        step,
    )

    cases = []
    seen = set()

    def add(value, label):
        if value not in seen:
            seen.add(value)
            cases.append({
                "value": value,
                "label": label,
                "expected_valid": _is_valid(
                    value,
                    lower,
                    upper,
                    lower_inclusive,
                    upper_inclusive,
                ),
            })

    if lower is not None:
        add(lower - step, "below_lower")
        add(lower, "at_lower")
        add(lower + step, "above_lower")

    if upper is not None:
        add(upper - step, "below_upper")
        add(upper, "at_upper")
        add(upper + step, "above_upper")

    return cases


def generate_equivalence_partitions(
    lower=None,
    upper=None,
    lower_inclusive=True,
    upper_inclusive=True,
    step=1,
):
    """Generate representatives of documented numeric input classes."""
    _validate_boundaries(
        lower,
        upper,
        lower_inclusive,
        upper_inclusive,
        step,
    )

    partitions = []

    if lower is not None:
        partitions.append({
            "name": "below_lower",
            "representative": lower - step,
            "expected_valid": False,
        })

    if lower is not None and upper is not None:
        if lower == upper:
            if lower_inclusive and upper_inclusive:
                partitions.append({
                    "name": "singleton_valid",
                    "representative": lower,
                    "expected_valid": True,
                })
            else:
                partitions.append({
                    "name": "empty_valid_interval",
                    "representative": lower,
                    "expected_valid": False,
                })

        else:
            representative = (lower + upper) / 2

            if (
                isinstance(lower, int)
                and isinstance(upper, int)
                and not isinstance(lower, bool)
                and not isinstance(upper, bool)
            ):
                representative = (lower + upper) // 2

            if (
                representative == lower
                and not lower_inclusive
            ):
                representative += step

            if (
                representative == upper
                and not upper_inclusive
            ):
                representative -= step

            if _is_valid(
                representative,
                lower,
                upper,
                lower_inclusive,
                upper_inclusive,
            ):
                partitions.append({
                    "name": "within_range",
                    "representative": representative,
                    "expected_valid": True,
                })

    elif lower is not None:
        representative = (
            lower if lower_inclusive else lower + step
        )

        partitions.append({
            "name": "at_or_above_lower",
            "representative": representative,
            "expected_valid": True,
        })

    elif upper is not None:
        representative = (
            upper if upper_inclusive else upper - step
        )

        partitions.append({
            "name": "at_or_below_upper",
            "representative": representative,
            "expected_valid": True,
        })

    if upper is not None:
        partitions.append({
            "name": "above_upper",
            "representative": upper + step,
            "expected_valid": False,
        })

    return partitions
