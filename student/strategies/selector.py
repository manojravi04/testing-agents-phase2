
"""Coordinate testing strategies and route eligible techniques to generators."""

from student.strategies.boundary import (
    generate_boundary_cases,
    generate_equivalence_partitions,
)
from student.strategies.metamorphic import get_applicable_relations
from student.strategies.property_based import select_properties
from student.strategies.mutation_guidance import get_mutation_guidance


TECHNIQUES = {
    "boundary_value": {
        "id": "boundary_value",
        "name": "Boundary Value Analysis",
        "description": "Test values at and around documented boundaries.",
    },
    "equivalence_partitioning": {
        "id": "equivalence_partitioning",
        "name": "Equivalence Partitioning",
        "description": "Group inputs into documented behavioural classes.",
    },
    "metamorphic": {
        "id": "metamorphic",
        "name": "Metamorphic Testing",
        "description": "Test documented relationships between executions.",
    },
    "property_based": {
        "id": "property_based",
        "name": "Property-Based Testing",
        "description": "Check documented properties across generated inputs.",
    },
    "mutation_guidance": {
        "id": "mutation_guidance",
        "name": "Mutation Testing Guidance",
        "description": "Recommend tests that could detect common code changes.",
    },
    "risk_based": {
        "id": "risk_based",
        "name": "Risk-Based Testing",
        "description": "Prioritize functions with potentially risky patterns.",
    },
}


GENERATOR_TECHNIQUES = {
    "boundary_value",
    "equivalence_partitioning",
    "property_based",
    "metamorphic",
}


RISK_WEIGHTS = {
    "conditional_branches": 2,
    "comparisons": 2,
    "loops": 2,
    "arithmetic": 2,
    "augmented_arithmetic": 1,
    "indexing": 3,
    "exception_handling": 1,
    "explicit_exceptions": 1,
    "state_changes": 3,
    "collections": 1,
}


def calculate_risk(features):
    """Calculate a heuristic risk score from detected code patterns."""
    if isinstance(features, dict):
        active_patterns = {
            pattern for pattern, enabled in features.items() if enabled
        }
    else:
        active_patterns = set(features)

    reasons = [
        pattern
        for pattern in RISK_WEIGHTS
        if pattern in active_patterns
    ]

    score = min(
        10,
        sum(RISK_WEIGHTS[pattern] for pattern in reasons),
    )

    if score >= 7:
        level = "high"
    elif score >= 4:
        level = "medium"
    else:
        level = "low"

    return {
        "score": score,
        "level": level,
        "reasons": reasons,
    }


def select_strategies(features):
    """Select strategies supported by detected or documented features."""
    selected = [TECHNIQUES["risk_based"]]

    if (
        features.get("boundaries")
        or features.get("lower") is not None
        or features.get("upper") is not None
    ):
        selected.extend([
            TECHNIQUES["boundary_value"],
            TECHNIQUES["equivalence_partitioning"],
        ])
    elif features.get("equivalence_partitions"):
        selected.append(TECHNIQUES["equivalence_partitioning"])

    if select_properties(features):
        selected.append(TECHNIQUES["property_based"])

    if get_applicable_relations(features):
        selected.append(TECHNIQUES["metamorphic"])

    if get_mutation_guidance(features):
        selected.append(TECHNIQUES["mutation_guidance"])

    return selected


def _has_supported_boundaries(features):
    """Check whether documented boundaries can be generated safely."""
    lower = features.get("lower")
    upper = features.get("upper")

    if lower is None and upper is None:
        return False

    for value in (lower, upper):
        if value is not None and (
            isinstance(value, bool)
            or not isinstance(value, (int, float))
        ):
            return False

    lower_inclusive = features.get("lower_inclusive", True)
    upper_inclusive = features.get("upper_inclusive", True)

    if not isinstance(lower_inclusive, bool):
        return False

    if not isinstance(upper_inclusive, bool):
        return False

    has_float_boundary = any(
        isinstance(value, float)
        for value in (lower, upper)
        if value is not None
    )

    if has_float_boundary:
        step = features.get("boundary_step")

        if (
            isinstance(step, bool)
            or not isinstance(step, (int, float))
            or step <= 0
        ):
            return False

    return True


def _build_generation_workflows(features, strategies):
    """
    Route selected techniques to available generator foundations.

    A selected strategy is not automatically generation-ready.
    Required specification data must be present before a workflow
    is marked ready.
    """
    selected_ids = {strategy["id"] for strategy in strategies}
    workflows = []

    if (
        "boundary_value" in selected_ids
        and _has_supported_boundaries(features)
    ):
        workflows.append({
            "technique": "boundary_value",
            "generator": "generate_boundary_cases",
            "ready": True,
        })

    if (
        "equivalence_partitioning" in selected_ids
        and _has_supported_boundaries(features)
    ):
        workflows.append({
            "technique": "equivalence_partitioning",
            "generator": "generate_equivalence_partitions",
            "ready": True,
        })

    if "property_based" in selected_ids:
        properties = select_properties(features)

        if properties:
            workflows.append({
                "technique": "property_based",
                "generator": "build_hypothesis_test",
                "properties": properties,
                "ready": True,
            })

    if "metamorphic" in selected_ids:
        relations = get_applicable_relations(features)

        if relations:
            workflows.append({
                "technique": "metamorphic",
                "generator": "build_assertion",
                "relations": relations,
                "ready": True,
            })

    return workflows


def build_test_plan(analysis, documented_features=None):
    """
    Build a prioritized per-function testing and generation plan.

    documented_features maps function names to specification-derived
    feature flags. These can be supplied by the specification extractor.
    """
    if not analysis.get("valid_python", False):
        raise ValueError(
            "Cannot build a test plan from invalid Python source."
        )

    documented_features = documented_features or {}
    plan = []

    for function in analysis.get("functions", []):
        name = function["function"]
        detected = function.get("features", {})

        # Documented features supplement static-analysis findings.
        features = {
            **detected,
            **documented_features.get(name, {}),
        }

        patterns = function.get("patterns", [])
        risk = calculate_risk(patterns)
        strategies = select_strategies(features)
        workflows = _build_generation_workflows(features, strategies)

        lower = features.get("lower")
        upper = features.get("upper")

        item = {
            "function": name,
            "file": function.get("file"),
            "module": function.get("module"),
            "line": function.get("line"),
            "features": features,
            "documented_boundaries": {
                key: features[key]
                for key in (
                    "lower",
                    "upper",
                    "lower_inclusive",
                    "upper_inclusive",
                    "boundary_step",
                    "invalid_exception",
                )
                if key in features
            },
            "risk": risk,
            "strategies": strategies,
            "generation_workflows": workflows,
            "properties": select_properties(features),
            "metamorphic_relations": get_applicable_relations(features),
            "mutation_guidance": get_mutation_guidance(features),
        }

        # Preserve function metadata needed by candidate generators.
        for metadata_key in (
            "signature",
            "arguments",
            "parameters",
            "return_annotation",
            "is_method",
            "class_name",
            "class_bases",
            "class_docstring",
            "constructor_parameters",
        ):
            if metadata_key in function:
                item[metadata_key] = function[metadata_key]

        # Generate concrete cases for all supported documented boundaries.
        if _has_supported_boundaries(features):
            step = features.get("boundary_step", 1)
            lower_inclusive = features.get("lower_inclusive", True)
            upper_inclusive = features.get("upper_inclusive", True)

            item["boundary_cases"] = generate_boundary_cases(
                lower=lower,
                upper=upper,
                lower_inclusive=lower_inclusive,
                upper_inclusive=upper_inclusive,
                step=step,
            )

            item["equivalence_partitions"] = (
                generate_equivalence_partitions(
                    lower=lower,
                    upper=upper,
                    lower_inclusive=lower_inclusive,
                    upper_inclusive=upper_inclusive,
                    step=step,
                )
            )

        plan.append(item)

    return sorted(
        plan,
        key=lambda item: item["risk"]["score"],
        reverse=True,
    )
