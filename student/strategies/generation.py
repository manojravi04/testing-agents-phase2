from student.strategies.cache_api_generation import generate_cache_api_candidates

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


def _class_mapping_candidates(plan):
    '''Generate conservative mapping tests from documented cache APIs.

    A method-name match alone is not enough. Require a cache/mapping class
    contract, a supported constructor, and a separately discovered set/get
    relationship. Source comparisons alone are not treated as a specification.
    '''
    groups = {}
    for item in plan:
        if not item.get("is_method") or not item.get("class_name"):
            continue
        key = (item.get("module"), item.get("class_name"))
        groups.setdefault(key, []).append(item)

    generated = []
    for (module, cls), methods in groups.items():
        if not isinstance(module, str) or not re.fullmatch(
            r"[A-Za-z_]\w*(\.[A-Za-z_]\w*)*", module
        ):
            continue
        if not isinstance(cls, str) or not re.fullmatch(
            r"[A-Za-z]\w*", cls
        ):
            continue

        names = {method.get("function") for method in methods}
        if "__setitem__" not in names:
            continue

        # A subclass may implement __setitem__ while inheriting
        # __getitem__ from a documented mapping base class.
        inherited_mapping = False
        if "__getitem__" not in names:
            bases = methods[0].get("class_bases") or []
            for base in bases:
                parent_name = base.rsplit(".", 1)[-1]
                parent_methods = groups.get((module, parent_name), [])
                parent_names = {m.get("function") for m in parent_methods}
                if {"__getitem__", "__setitem__"}.issubset(parent_names) and any(
                    relation.get("relationship") == "mapping_set_get_consistency"
                    for parent_method in parent_methods
                    for relation in parent_method.get("metamorphic_suggestions", [])
                ):
                    inherited_mapping = True
                    break
            if not inherited_mapping:
                continue

        sample = next(
            (method for method in methods
             if method.get("function") == "__setitem__"),
            methods[0],
        )
        doc = (sample.get("class_docstring") or "").lower()
        bases = sample.get("class_bases") or []
        # Documentation and public class inheritance constrain the mapping
        # protocol assumption. Do not emit tests for arbitrary dunder pairs.
        if not (
            "mutable mapping" in doc
            or ("cache" in doc and any(
                base.rsplit(".", 1)[-1] in {"Cache", "MutableMapping"}
                for base in bases
            ))
        ):
            continue

        parameters = sample.get("constructor_parameters") or []
        positional = [p for p in parameters if p.get("name") != "self"]
        if not positional or positional[0].get("name") != "maxsize":
            continue
        if any(
            p.get("name") != "maxsize" and not p.get("has_default")
            for p in positional
        ):
            continue

        own_mapping = any(
            suggestion.get("relationship") == "mapping_set_get_consistency"
            and suggestion.get("class") == cls
            and set(suggestion.get("operations", [])) == {
                "__setitem__", "__getitem__"
            }
            for method in methods
            for suggestion in method.get("metamorphic_suggestions", [])
        )
        if not (own_mapping or inherited_mapping):
            continue

        source = f'''import pytest
from {module} import {cls}


@pytest.mark.parametrize("capacity", [1, 2, 3])
def test_{cls}_mapping_roundtrip_at_capacity(capacity):
    cache = {cls}(maxsize=capacity)
    for index in range(capacity):
        key = "key" + str(index)
        cache[key] = index
        assert cache[key] == index
    assert len(cache) == capacity
    cache["key0"] = 100
    assert cache["key0"] == 100
    assert len(cache) == capacity


@pytest.mark.parametrize("capacity", [1, 2, 3])
def test_{cls}_capacity_when_adding_another_key(capacity):
    cache = {cls}(maxsize=capacity)
    for index in range(capacity):
        cache["key" + str(index)] = index
    cache["new-key"] = 999
    assert len(cache) == capacity
    assert cache["new-key"] == 999
'''
        generated.append(_make_candidate(
            cls, "class_mapping_boundary_metamorphic", source
        ))

        # Weighted size is a documented part of Cache's public API.
        # Use a deterministic size function and avoid relying on the
        # eviction order of an unordered base cache.
        if (
            cls == "Cache"
            and "mutable mapping" in doc
            and any(p.get("name") == "getsizeof" and p.get("has_default")
                    for p in positional)
            and {"currsize", "maxsize", "getsizeof"}.issubset(names)
        ):
            weighted_source = f'''import pytest
from {module} import {cls}


def test_{cls}_weighted_size_and_replacement():
    cache = {cls}(maxsize=5, getsizeof=len)
    cache["first"] = "aa"
    cache["second"] = "bbb"
    assert cache.currsize == 5
    cache["first"] = "a"
    assert cache.currsize == 4
    cache["first"] = "aaaa"
    assert cache["first"] == "aaaa"
    assert cache.currsize == 4
    assert "second" not in cache


def test_{cls}_rejects_oversized_value_without_losing_items():
    cache = {cls}(maxsize=5, getsizeof=len)
    cache["existing"] = "abc"
    with pytest.raises(ValueError):
        cache["oversized"] = "123456"
    assert cache["existing"] == "abc"
    assert cache.currsize == 3
    assert "oversized" not in cache
'''
            generated.append(_make_candidate(
                cls, "class_weighted_capacity", weighted_source
            ))

        # Only generate policy-specific assertions for recognizable public
        # cache contracts. Avoid guessing tie-breaking behavior or using
        # private frequency/ordering counters.
        policy = None
        if cls == "LRUCache" and "least recently used" in doc:
            policy = "lru"
        elif cls == "LFUCache" and "least frequently used" in doc:
            policy = "lfu"
        elif cls == "FIFOCache" and "first in first out" in doc:
            policy = "fifo"

        if policy == "lru":
            policy_source = f'''from {module} import {cls}


def test_{cls}_access_changes_eviction_priority():
    cache = {cls}(maxsize=3)
    cache["old"] = 1
    cache["middle"] = 2
    cache["recent"] = 3
    assert cache["old"] == 1
    cache["new"] = 4
    assert set(cache) == {{"old", "recent", "new"}}
'''
        elif policy == "lfu":
            policy_source = f'''from {module} import {cls}


def test_{cls}_strictly_least_used_item_is_evicted():
    cache = {cls}(maxsize=3)
    cache["hot"] = 1
    cache["warm"] = 2
    cache["cold"] = 3
    for _ in range(3):
        assert cache["hot"] == 1
    assert cache["warm"] == 2
    cache["new"] = 4
    assert set(cache) == {{"hot", "warm", "new"}}
'''
        elif policy == "fifo":
            policy_source = f'''from {module} import {cls}


def test_{cls}_reading_does_not_change_insertion_order():
    cache = {cls}(maxsize=3)
    cache["old"] = 1
    cache["middle"] = 2
    cache["recent"] = 3
    assert cache["old"] == 1
    cache["new"] = 4
    assert set(cache) == {{"middle", "recent", "new"}}
'''
        else:
            policy_source = None

        if policy_source:
            generated.append(_make_candidate(
                cls, f"class_{policy}_eviction", policy_source
            ))
    return generated


def _expiration_boundary_candidates(plan):
    """Create clock-controlled tests only for documented TTL/TLRU cache APIs."""
    groups = {}
    for item in plan:
        if item.get("is_method") and item.get("class_name"):
            key = (item.get("module"), item.get("class_name"))
            groups.setdefault(key, []).append(item)

    generated = []
    for (module, cls), methods in groups.items():
        if cls not in {"TTLCache", "TLRUCache"}:
            continue
        if not isinstance(module, str) or not re.fullmatch(
            r"[A-Za-z_]\w*(\.[A-Za-z_]\w*)*", module
        ):
            continue
        names = {m.get("function") for m in methods}
        needed = {"__init__", "__setitem__", "__getitem__", "__iter__", "expire"}
        if not needed.issubset(names):
            continue
        sample = next(m for m in methods if m.get("function") == "__init__")
        doc = (sample.get("class_docstring") or "").lower()
        constructor = sample.get("constructor_parameters") or []
        params = {p.get("name"): p for p in constructor}
        required = {"maxsize", "timer", "ttl" if cls == "TTLCache" else "ttu"}
        if not required.issubset(params) or not params["timer"].get("has_default"):
            continue
        if cls == "TTLCache" and not ("time-to-live" in doc or "ttl" in doc):
            continue
        if cls == "TLRUCache" and not ("time aware" in doc or "time-aware" in doc):
            continue
        if any(p.get("name") not in required | {"self"}
               and not p.get("has_default") for p in constructor):
            continue
        # A template for the known public cachetools API, not a generic
        # inference from an arbitrary class that happens to have these names.
        if module != "cachetools" and not module.startswith("cachetools."):
            continue
        construction = (
            f"{cls}(maxsize=3, ttl=5, timer=clock)"
            if cls == "TTLCache" else
            f"{cls}(maxsize=3, ttu=lambda key, value, now: now + 5, timer=clock)"
        )
        source = f'''import pytest
from {module} import {cls}


class FakeClock:
    def __init__(self):
        self.now = 100.0

    def __call__(self):
        return self.now


def test_{cls}_expiration_exact_boundary():
    clock = FakeClock()
    cache = {construction}
    cache["key"] = "value"
    clock.now = 104.999
    assert cache["key"] == "value"
    assert "key" in cache
    clock.now = 105.0
    assert "key" not in cache
    with pytest.raises(KeyError):
        cache["key"]
    assert list(cache) == []


def test_{cls}_independent_expiration_times():
    clock = FakeClock()
    cache = {construction}
    cache["early"] = 1
    clock.now = 103.0
    cache["late"] = 2
    clock.now = 105.0
    assert "early" not in cache
    assert "late" in cache
    assert set(cache) == {{"late"}}
    assert cache["late"] == 2
    clock.now = 108.0
    assert "late" not in cache
    assert list(cache) == []
'''
        generated.append(_make_candidate(cls, "class_expiration_boundary", source))
    return generated


def _sorted_collection_candidates(plan):
    """Generate documented public sequence/set metamorphic and edge tests.

    Require both the canonical sortedcontainers module and the class's
    documented collection contract; never infer semantics from method names
    alone. Candidate expectations use ordinary Python list/set invariants.
    """
    groups = {}
    for item in plan:
        if item.get("is_method") and item.get("class_name"):
            groups.setdefault(
                (item.get("module"), item.get("class_name")), []
            ).append(item)

    candidates = []
    for (module, cls), methods in groups.items():
        expected_modules = {
            "SortedList": "sortedcontainers.sortedlist",
            "SortedSet": "sortedcontainers.sortedset",
        }
        if module != expected_modules.get(cls):
            continue
        names = {method.get("function") for method in methods}
        if not {"__init__", "add", "remove", "__getitem__"}.issubset(names):
            continue
        doc = (methods[0].get("class_docstring") or "").lower()
        contract = {
            "SortedList": ("sorted list", "sorted mutable sequence"),
            "SortedSet": ("sorted set", "sorted mutable set"),
        }
        if not all(phrase in doc for phrase in contract[cls]):
            continue
        constructor = next(
            (m.get("constructor_parameters", []) for m in methods
             if m.get("function") == "__init__"), []
        )
        if any(p.get("name") not in {"self", "iterable", "key"}
               and not p.get("has_default") for p in constructor):
            continue
        if cls == "SortedList":
            source = f"""import pytest
from {module} import {cls}


@pytest.mark.parametrize("values", [[], [3], [3, 1, 2], [2, 2, 1, 3]])
def test_{cls}_sorting_and_duplicates(values):
    collection = {cls}(values)
    assert list(collection) == sorted(values)
    assert len(collection) == len(values)


def test_{cls}_add_remove_roundtrip_and_boundaries():
    collection = {cls}([3, 1, 2, 2])
    before = list(collection)
    collection.add(2)
    assert list(collection) == [1, 2, 2, 2, 3]
    collection.remove(2)
    assert list(collection) == before
    collection.add(0)
    collection.add(4)
    assert collection[0] == 0
    assert collection[-1] == 4
    assert collection[:3] == [0, 1, 2]
    assert collection[::-1] == [4, 3, 2, 2, 1, 0]
    with pytest.raises(IndexError):
        _ = collection[len(collection)]
    with pytest.raises(ValueError):
        collection.remove(999)


def test_{cls}_bulk_update_matches_reference_sequence():
    collection = {cls}([4, 1, 2])
    collection.update([2, 3, 3, 0])
    assert list(collection) == sorted([4, 1, 2, 2, 3, 3, 0])
    assert collection.index(3) == 4


def test_{cls}_discard_empty_and_missing_is_noop():
    collection = {cls}()
    collection.discard(5)
    assert list(collection) == []
    collection.add(3)
    collection.discard(99)
    assert list(collection) == [3]
    collection.discard(3)
    assert list(collection) == []


def test_{cls}_negative_index_bounds():
    collection = {cls}([10, 20, 30, 40, 50])
    assert collection.index(30, 0, -2) == 2
    assert collection.index(40, 0, -1) == 3
    with pytest.raises(ValueError):
        collection.index(50, 0, -1)
    assert collection.index(50, -1, None) == 4
"""
        else:
            source = f"""import pytest
from {module} import {cls}


@pytest.mark.parametrize("values", [[], [3], [3, 1, 2], [2, 2, 1, 3]])
def test_{cls}_sorting_and_uniqueness(values):
    collection = {cls}(values)
    assert list(collection) == sorted(set(values))
    assert len(collection) == len(set(values))


def test_{cls}_add_remove_roundtrip_and_boundaries():
    collection = {cls}([3, 1, 2, 2])
    before = list(collection)
    collection.add(2)
    assert list(collection) == before
    collection.add(4)
    assert list(collection) == [1, 2, 3, 4]
    collection.remove(4)
    assert list(collection) == before
    assert collection[0] == 1
    assert collection[-1] == 3
    with pytest.raises(IndexError):
        _ = collection[len(collection)]
    with pytest.raises(KeyError):
        collection.remove(999)


def test_{cls}_bulk_update_matches_set_union():
    collection = {cls}([4, 1, 2])
    collection.update([2, 3, 3, 0])
    assert list(collection) == [0, 1, 2, 3, 4]
    collection.discard(99)
    assert list(collection) == [0, 1, 2, 3, 4]


def test_{cls}_membership_after_add_and_discard():
    collection = {cls}([2, 4, 6])
    assert 2 in collection
    assert 4 in collection
    assert 3 not in collection
    collection.add(3)
    assert 3 in collection
    collection.discard(3)
    assert 3 not in collection
    assert 2 in collection
    assert 4 in collection
    assert 6 in collection
"""
        candidates.append(_make_candidate(cls, "sorted_collection_properties", source))
    return candidates


def _sorted_key_collection_candidates(plan):
    """Generate documented key-aware list tests using reference collections."""
    groups = {}
    for item in plan:
        if item.get("is_method") and item.get("class_name"):
            groups.setdefault(
                (item.get("module"), item.get("class_name")), []
            ).append(item)

    generated = []
    for (module, cls), methods in groups.items():
        if module != "sortedcontainers.sortedlist" or cls != "SortedKeyList":
            continue
        names = {item.get("function") for item in methods}
        required = {"__init__", "add", "discard", "count", "__contains__", "irange_key"}
        if not required.issubset(names):
            continue
        init = next(m for m in methods if m.get("function") == "__init__")
        doc = (init.get("class_docstring") or "").lower()
        if "sorted-key list" not in doc or "key function" not in doc:
            continue
        parameters = init.get("constructor_parameters") or []
        if not any(p.get("name") == "key" for p in parameters):
            continue
        if any(p.get("name") not in {"self", "iterable", "key"}
               and not p.get("has_default") for p in parameters):
            continue

        source = '''from sortedcontainers import SortedKeyList, SortedList


def test_SortedKeyList_membership_transitions():
    values = SortedKeyList([-4, 2, 5], key=abs)
    assert -4 in values
    assert 4 not in values
    values.add(4)
    assert 4 in values
    assert -4 in values
    values.discard(4)
    assert 4 not in values
    assert -4 in values
    values.discard(100)
    assert sorted(values) == [-4, 2, 5]


def test_SortedKeyList_count_and_duplicates():
    values = SortedKeyList([3, -3, 3, 2], key=abs)
    assert values.count(3) == 2
    assert values.count(-3) == 1
    assert values.count(99) == 0
    values.discard(3)
    assert values.count(3) == 1
    values.discard(3)
    assert values.count(3) == 0
    assert values.count(-3) == 1


def test_SortedKeyList_irange_key_boundaries():
    data = [-7, -3, -2, 1, 2, 4, 7]
    values = SortedKeyList(data, key=abs)
    expected = sorted(data, key=abs)
    assert list(values.irange_key(2, 4)) == [
        x for x in expected if 2 <= abs(x) <= 4
    ]
    assert list(values.irange_key(2, 4, inclusive=(False, False))) == [
        x for x in expected if 2 < abs(x) < 4
    ]
    assert list(values.irange_key(5, 5)) == []


def test_SortedList_pop_and_discard_against_list():
    data = [9, 1, 7, 3, 5, 3, 8]
    values = SortedList(data)
    expected = sorted(data)
    for index in (-1, 0, 2):
        assert values.pop(index) == expected.pop(index)
        assert list(values) == expected
    values.discard(3)
    expected.remove(3)
    assert list(values) == expected
    values.discard(999)
    assert list(values) == expected
'''
        generated.append(_make_candidate(
            cls, "sorted_key_collection_properties", source
        ))
    return generated


def generate_candidate_tests(plan, max_candidates=50):
    """Dispatch selected workflows and return deduplicated test sources."""
    if type(max_candidates) is not int or max_candidates <= 0:
        return []

    if not isinstance(plan, list):
        return []

    candidates = []
    seen = set()

    # Class-aware generation runs separately from the existing function-only
    # path so that importing a method as a module-level function stays banned.
    for candidate in (
        _class_mapping_candidates(plan)
        + _expiration_boundary_candidates(plan)
        + _sorted_collection_candidates(plan)
        + _sorted_key_collection_candidates(plan)
        + generate_cache_api_candidates(plan, _make_candidate)
    ):
        if len(candidates) >= max_candidates:
            break
        valid, problems = validate_test_source(candidate["source"])
        if valid and candidate["digest"] not in seen:
            seen.add(candidate["digest"])
            candidates.append(candidate)
        elif not valid:
            print("Rejected class candidate: " + "; ".join(problems))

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

