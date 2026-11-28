"""Coordinate testing strategies and prioritize functions by risk."""

from student.strategies.boundary import (
    generate_boundary_cases,
    generate_equivalence_partitions,
)
from student.strategies.metamorphic import get_applicable_relations
from student.strategies.property_based import select_properties
from student.strategies.mutation_guidance import get_mutation_guidance


TECHNIQUES = {
    "boundary_value": {
        "name": "Boundary Value Analysis",
        "description": "Test values at and around important boundaries.",
    },
    "equivalence_partitioning": {
        "name": "Equivalence Partitioning",
        "description": "Group inputs into classes expected to behave similarly.",
    },
    "metamorphic": {
        "name": "Metamorphic Testing",
        "description": "Test documented relationships between multiple executions.",
    },
    "property_based": {
        "name": "Property-Based Testing",
        "description": "Check documented properties across generated inputs.",
    },
    "mutation_guidance": {
        "name": "Mutation Testing Guidance",
        "description": "Recommend tests that could detect common code changes.",
    },
    "risk_based": {
        "name": "Risk-Based Testing",
        "description": "Prioritize functions with more potentially risky patterns.",
    },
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
    """Calculate a simple heuristic risk score from detected patterns."""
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
    """
    Select techniques from detected and documented feature flags.

    Boundary and property assumptions must be supplied by specification
    analysis, not inferred solely from source-code syntax.
    """
    selected = [TECHNIQUES["risk_based"]]

    if features.get("boundaries"):
        selected.append(TECHNIQUES["boundary_value"])
        selected.append(TECHNIQUES["equivalence_partitioning"])

    if features.get("equivalence_partitions"):
        if TECHNIQUES["equivalence_partitioning"] not in selected:
            selected.append(TECHNIQUES["equivalence_partitioning"])

    if select_properties(features):
        selected.append(TECHNIQUES["property_based"])

    if get_applicable_relations(features):
        selected.append(TECHNIQUES["metamorphic"])

    if get_mutation_guidance(features):
        selected.append(TECHNIQUES["mutation_guidance"])

    return selected


def build_test_plan(analysis, documented_features=None):
    """
    Build a prioritized testing plan for analyzed functions.

    documented_features should map function names to feature flags
    established from project documentation or specification analysis.
    """
    if not analysis.get("valid_python", False):
        raise ValueError("Cannot build a test plan from invalid Python source.")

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

        risk = calculate_risk(function.get("patterns", []))
        strategies = select_strategies(features)

        item = {
            "function": name,
            "line": function["line"],
            "risk": risk,
            "strategies": strategies,
            "properties": select_properties(features),
            "metamorphic_relations": get_applicable_relations(features),
            "mutation_guidance": get_mutation_guidance(features),
        }

        # Generate integer-range candidates only when documented
        # integer boundaries are explicitly supplied.
        if features.get("boundaries"):
            lower = features.get("lower")
            upper = features.get("upper")

            item["boundary_cases"] = generate_boundary_cases(
                lower=lower,
                upper=upper,
            )
            item["equivalence_partitions"] = (
                generate_equivalence_partitions(
                    lower=lower,
                    upper=upper,
                )
            )

        plan.append(item)

    return sorted(
        plan,
        key=lambda item: item["risk"]["score"],
        reverse=True,
    )
