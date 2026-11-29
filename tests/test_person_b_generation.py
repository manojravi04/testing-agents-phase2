"""Regression tests for conservative class-based Person B generation."""
import importlib.machinery
import importlib.util
from pathlib import Path

import pytest

from student.strategies.generation import generate_candidate_tests
from student.strategies.selector import build_test_plan
from student.strategies.static_analysis import analyze_source
from student.strategies.validation import validate_test_source


def _load_metatool():
    path = Path(__file__).resolve().parents[1] / 'student/tools/metamorphic_testing'
    loader = importlib.machinery.SourceFileLoader('phase2_metatool', str(path))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


def _plan_from_source(source, module, file='example.py', relationships=()):
    functions = analyze_source(source)['functions']
    for function in functions:
        function['module'] = module
        function['file'] = file
    plan = build_test_plan({'valid_python': True, 'functions': functions})
    for item in plan:
        item['metamorphic_suggestions'] = [
            relation for relation in relationships
            if relation['class'] == item.get('class_name')
            and item['function'] in relation['operations']
        ]
    return plan


def test_generates_class_mapping_tests_for_cachetools(tmp_path):
    cachetools = pytest.importorskip('cachetools')
    path = Path(cachetools.__file__)
    relationships = _load_metatool().inspect_file(path)
    plan = _plan_from_source(path.read_text(), 'cachetools',
                             file='cachetools/__init__.py', relationships=relationships)
    candidates = generate_candidate_tests(plan)
    names = {candidate['function'] for candidate in candidates
             if candidate['technique'] == 'class_mapping_boundary_metamorphic'}
    assert {'Cache', 'LRUCache', 'LFUCache'} <= names
    assert 'TLRUCache' not in names
    assert 'TTLCache' not in names

    for candidate in candidates:
        valid, problems = validate_test_source(candidate['source'])
        assert valid, problems
        if candidate['technique'] == 'class_mapping_boundary_metamorphic':
            (tmp_path / candidate['filename']).write_text(candidate['source'])
    # Execute every generated mapping test against the correct package.
    assert pytest.main(['-q', '--import-mode=importlib', str(tmp_path)]) == 0


def test_rejects_arbitrary_class_with_mapping_dunders():
    source = '''class Strange:
    def __init__(self, maxsize): pass
    def __setitem__(self, key, value): pass
    def __getitem__(self, key): return 123
'''
    relationships = [{
        'class': 'Strange', 'relationship': 'mapping_set_get_consistency',
        'operations': ['__setitem__', '__getitem__'],
        'requires_spec_validation': True,
    }]
    plan = _plan_from_source(source, 'example', relationships=relationships)
    assert generate_candidate_tests(plan) == []


def test_rejects_cache_without_mapping_relation():
    source = '''class FakeCache(MutableMapping):
    """Mutable mapping to serve as a cache."""
    def __init__(self, maxsize): pass
    def __setitem__(self, key, value): pass
    def __getitem__(self, key): return 123
'''
    plan = _plan_from_source(source, 'example')
    assert generate_candidate_tests(plan) == []


def test_metadata_retained_for_constructor_and_class():
    source = '''class TinyCache(MutableMapping):
    """Mutable mapping cache."""
    def __init__(self, maxsize, something=None): pass
    def __setitem__(self, key, value): pass
    def __getitem__(self, key): return value
'''
    plan = _plan_from_source(source, 'example')
    setter = next(item for item in plan if item['function'] == '__setitem__')
    assert setter['class_name'] == 'TinyCache'
    assert setter['class_bases'] == ['MutableMapping']
    assert setter['class_docstring'] == 'Mutable mapping cache.'
    assert [p['name'] for p in setter['constructor_parameters']] == [
        'self', 'maxsize', 'something'
    ]


def test_generates_distinct_policy_tests_for_cachetools(tmp_path):
    cachetools = pytest.importorskip('cachetools')
    path = Path(cachetools.__file__)
    relationships = _load_metatool().inspect_file(path)
    plan = _plan_from_source(path.read_text(), 'cachetools',
                             file='cachetools/__init__.py', relationships=relationships)
    candidates = generate_candidate_tests(plan)
    policy_candidates = [c for c in candidates
                         if c['technique'].startswith('class_')
                         and c['technique'].endswith('_eviction')]
    assert {(c['function'], c['technique']) for c in policy_candidates} == {
        ('LRUCache', 'class_lru_eviction'),
        ('LFUCache', 'class_lfu_eviction'),
        ('FIFOCache', 'class_fifo_eviction'),
    }
    for candidate in policy_candidates:
        valid, problems = validate_test_source(candidate['source'])
        assert valid, problems
        (tmp_path / candidate['filename']).write_text(candidate['source'])
    assert pytest.main(['-q', '--import-mode=importlib', str(tmp_path)]) == 0


def test_arbitrary_class_not_given_policy_eviction_tests():
    source = '''class Bogus:
    """Least Recently Used (LRU) cache implementation."""
    def __init__(self, maxsize): pass
    def __setitem__(self, key, value): pass
    def __getitem__(self, key): return 42
'''
    relations = [{
        'class': 'Bogus', 'relationship': 'mapping_set_get_consistency',
        'operations': ['__setitem__', '__getitem__'],
    }]
    plan = _plan_from_source(source, 'example', relationships=relations)
    assert generate_candidate_tests(plan) == []


def test_generates_fifo_inherited_mapping_policy_tests(tmp_path):
    cachetools = pytest.importorskip('cachetools')
    path = Path(cachetools.__file__)
    relationships = _load_metatool().inspect_file(path)
    plan = _plan_from_source(path.read_text(), 'cachetools',
                             file='cachetools/__init__.py', relationships=relationships)
    candidates = generate_candidate_tests(plan, max_candidates=100)
    fifo = [candidate for candidate in candidates
            if candidate['function'] == 'FIFOCache']
    assert {'class_mapping_boundary_metamorphic', 'class_fifo_eviction'} <= {
        candidate['technique'] for candidate in fifo
    }
    for candidate in fifo:
        valid, problems = validate_test_source(candidate['source'])
        assert valid, problems
        (tmp_path / candidate['filename']).write_text(candidate['source'])
    assert pytest.main(['-q', '--import-mode=importlib', str(tmp_path)]) == 0


def test_generates_weighted_capacity_tests_for_documented_cache(tmp_path):
    cachetools = pytest.importorskip('cachetools')
    path = Path(cachetools.__file__)
    relationships = _load_metatool().inspect_file(path)
    plan = _plan_from_source(path.read_text(), 'cachetools',
                             file='cachetools/__init__.py', relationships=relationships)
    candidates = generate_candidate_tests(plan, max_candidates=100)
    weighted = [candidate for candidate in candidates
                if candidate['technique'] == 'class_weighted_capacity']
    assert len(weighted) == 1
    assert weighted[0]['function'] == 'Cache'
    valid, problems = validate_test_source(weighted[0]['source'])
    assert valid, problems
    (tmp_path / weighted[0]['filename']).write_text(weighted[0]['source'])
    assert pytest.main(['-q', '--import-mode=importlib', str(tmp_path)]) == 0


def test_generates_documented_expiration_boundaries_for_cachetools(tmp_path):
    cachetools = pytest.importorskip('cachetools')
    path = Path(cachetools.__file__)
    plan = _plan_from_source(path.read_text(), 'cachetools',
                             file='cachetools/__init__.py')
    candidates = generate_candidate_tests(plan, max_candidates=100)
    expiration = [c for c in candidates if c['technique'] == 'class_expiration_boundary']
    assert {c['function'] for c in expiration} == {'TTLCache', 'TLRUCache'}
    for candidate in expiration:
        valid, problems = validate_test_source(candidate['source'])
        assert valid, problems
        (tmp_path / candidate['filename']).write_text(candidate['source'])
    assert pytest.main(['-q', '--import-mode=importlib', str(tmp_path)]) == 0


def test_rejects_unrelated_time_based_class():
    source = '''class TTLCache:
    """A time-to-live cache."""
    def __init__(self, maxsize, ttl, timer=lambda: 0): pass
    def __setitem__(self, key, value): pass
    def __getitem__(self, key): return 0
    def __iter__(self): return iter(())
    def expire(self): pass
'''
    plan = _plan_from_source(source, 'unrelated')
    assert not [c for c in generate_candidate_tests(plan)
                if c['technique'] == 'class_expiration_boundary']


def test_generates_sorted_collection_cases_for_documented_classes(tmp_path):
    from sortedcontainers import SortedList, SortedSet
    for cls in (SortedList, SortedSet):
        path = Path(__import__(cls.__module__, fromlist=[cls.__name__]).__file__)
        plan = _plan_from_source(path.read_text(), cls.__module__, file=str(path))
        candidates = [c for c in generate_candidate_tests(plan, max_candidates=100)
                      if c["technique"] == "sorted_collection_properties"]
        assert any(c["function"] == cls.__name__ for c in candidates)
        for candidate in candidates:
            valid, issues = validate_test_source(candidate["source"])
            assert valid, issues
            (tmp_path / candidate["filename"]).write_text(candidate["source"])
    assert pytest.main(["-q", "--import-mode=importlib", str(tmp_path)]) == 0


def test_does_not_generate_sorted_tests_for_unrelated_class():
    source = """class SortedList:
    \"\"\"Sorted list is a sorted mutable sequence.\"\"\"
    def __init__(self, iterable=None): pass
    def add(self, value): pass
    def remove(self, value): pass
    def __getitem__(self, index): return 123
"""
    plan = _plan_from_source(source, "unrelated.sortedlist")
    assert not [c for c in generate_candidate_tests(plan)
                if c["technique"] == "sorted_collection_properties"]


def test_sorted_list_boundary_cases_are_generated():
    import sortedcontainers.sortedlist as module
    path = Path(module.__file__)
    plan = _plan_from_source(path.read_text(), module.__name__, file=str(path))
    candidates = [c for c in generate_candidate_tests(plan, max_candidates=100)
                  if c['function'] == 'SortedList'
                  and c['technique'] == 'sorted_collection_properties']
    assert len(candidates) == 1
    source = candidates[0]['source']
    assert 'def test_SortedList_discard_empty_and_missing_is_noop' in source
    assert 'def test_SortedList_negative_index_bounds' in source
    assert validate_test_source(source)[0]


def test_sorted_set_membership_transition_is_generated():
    import sortedcontainers.sortedset as module
    path = Path(module.__file__)
    plan = _plan_from_source(path.read_text(), module.__name__, file=str(path))
    candidates = [c for c in generate_candidate_tests(plan, max_candidates=100)
                  if c['function'] == 'SortedSet'
                  and c['technique'] == 'sorted_collection_properties']
    assert len(candidates) == 1
    source = candidates[0]['source']
    assert 'def test_SortedSet_membership_after_add_and_discard' in source
    assert validate_test_source(source)[0]


def test_generates_key_aware_collection_tests(tmp_path):
    import sortedcontainers.sortedlist as module
    path = Path(module.__file__)
    plan = _plan_from_source(path.read_text(), module.__name__, file=str(path))
    candidates = [c for c in generate_candidate_tests(plan, max_candidates=100)
                  if c['technique'] == 'sorted_key_collection_properties']
    assert len(candidates) == 1
    assert candidates[0]['function'] == 'SortedKeyList'
    source = candidates[0]['source']
    assert 'def test_SortedKeyList_irange_key_boundaries' in source
    assert 'def test_SortedList_pop_and_discard_against_list' in source
    assert validate_test_source(source)[0]
    (tmp_path / candidates[0]['filename']).write_text(source)
    assert pytest.main(['-q', '--import-mode=importlib', str(tmp_path)]) == 0


def test_does_not_generate_key_aware_tests_for_unrelated_class():
    source = """class SortedKeyList:
    \"\"\"A sorted-key list maintains a key function.\"\"\"
    def __init__(self, iterable=None, key=None): pass
    def add(self, value): pass
    def discard(self, value): pass
    def count(self, value): return 0
    def __contains__(self, value): return False
    def irange_key(self, minimum=None, maximum=None): return iter(())
"""
    plan = _plan_from_source(source, 'unrelated.sortedlist')
    assert not [c for c in generate_candidate_tests(plan)
                if c['technique'] == 'sorted_key_collection_properties']
