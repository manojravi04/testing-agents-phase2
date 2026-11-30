import pytest
from cachetools import LRUCache

def test_defaultsize_getitem_returns_one():
    """Test that _DefaultSize.__getitem__ returns 1 (the expected size)."""
    cache = LRUCache(maxsize=10)
    cache['key'] = 'value'
    assert cache.get('key') == 'value'

def test_defaultsize_getitem_with_one_maxsize():
    """Test __getitem__ behavior with maxsize=1 (boundary: exactly 1 item)."""
    cache = LRUCache(maxsize=1)
    cache['key'] = 'value'
    assert cache.get('key') == 'value'
    cache['other'] = 'other_value'
    assert cache.get('other') == 'other_value'
    assert cache.get('key') is None

def test_defaultsize_getitem_with_two_maxsize():
    """Test __getitem__ behavior with maxsize=2 (just past limit of 1)."""
    cache = LRUCache(maxsize=2)
    cache['x'] = '10'
    cache['y'] = '20'
    assert cache.get('x') == '10'
    assert cache.get('y') == '20'
    cache['z'] = '30'
    assert cache.get('z') == '30'
    assert cache.get('x') is None
    assert cache.get('y') == '20'

def test_defaultsize_getitem_with_many_operations():
    """Test __getitem__ after many operations (state after several operations)."""
    cache = LRUCache(maxsize=5)
    for i in range(10):
        cache[f'key{i}'] = f'value{i}'
    for i in range(5, 10):
        assert cache.get(f'key{i}') == f'value{i}'
    for i in range(5):
        assert cache.get(f'key{i}') is None

def test_defaultsize_getitem_with_larger_maxsize():
    """Test __getitem__ with larger maxsize (3 items)."""
    cache = LRUCache(maxsize=3)
    cache['a'] = '1'
    cache['b'] = '2'
    cache['c'] = '3'
    assert cache.get('a') == '1'
    assert cache.get('b') == '2'
    assert cache.get('c') == '3'
    cache['d'] = '4'
    assert cache.get('a') is None
    assert cache.get('b') == '2'
    assert cache.get('c') == '3'
    assert cache.get('d') == '4'

def test_defaultsize_getitem_repeated_access():
    """Test __getitem__ with repeated access (LRU behavior)."""
    cache = LRUCache(maxsize=2)
    cache['a'] = '1'
    cache['b'] = '2'
    _ = cache.get('a')
    cache['c'] = '3'
    assert cache.get('a') == '1'
    assert cache.get('b') is None
    assert cache.get('c') == '3'
