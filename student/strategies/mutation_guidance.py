"""Recommend tests that can detect common code mutations."""


MUTATION_TYPES = {
    "comparison": {
        "description": "Change a comparison operator, such as >= to >.",
        "recommendation": "Test values immediately below, at, and above documented boundaries.",
    },
    "boolean": {
        "description": "Replace a boolean condition with its opposite.",
        "recommendation": "Test inputs that make each documented condition true and false.",
    },
    "arithmetic": {
        "description": "Change an arithmetic operator, such as + to -.",
        "recommendation": "Test numeric examples with independently justified expected results.",
    },
    "return_value": {
        "description": "Change or remove a returned value.",
        "recommendation": "Assert exact documented return values and return types.",
    },
    "exception": {
        "description": "Remove or change an exception.",
        "recommendation": "Test documented invalid inputs and expected exception types.",
    },
    "collection": {
        "description": "Change collection operations or element handling.",
        "recommendation": "Test empty, single-item, duplicate, and multiple-item collections where applicable.",
    },
    "stateful": {
        "description": "Change or remove an object state update.",
        "recommendation": "Check documented state before and after operations, including repeated operations.",
    },
}


FEATURE_MAPPING = {
    "comparisons": ["comparison", "boolean"],
    "conditional_branches": ["boolean"],
    "conditionals": ["boolean"],
    "arithmetic": ["arithmetic"],
    "augmented_arithmetic": ["arithmetic"],
    "returns": ["return_value"],
    "exceptions": ["exception"],
    "exception_handling": ["exception"],
    "explicit_exceptions": ["exception"],
    "collections": ["collection"],
    "indexing": ["collection"],
    "stateful": ["stateful"],
    "state_changes": ["stateful"],
}


def get_mutation_guidance(features):
    """Select mutation recommendations relevant to detected features."""
    selected = []

    for feature, mutation_names in FEATURE_MAPPING.items():
        if features.get(feature, False):
            for name in mutation_names:
                if name not in selected:
                    selected.append(name)

    return [
        {
            "name": name,
            **MUTATION_TYPES[name],
        }
        for name in selected
    ]
