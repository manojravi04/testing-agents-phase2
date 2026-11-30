import pytest
from cachetools import LFUCache

def test_lfu_setitem_basic():
    """Test basic setitem with small cache."""
    cache = LFUCache(maxsize=2)
    cache['a'] = 1
    assert len(cache) == 1
    assert cache['a'] == 1

def test_lfu_setitem_evicts_least_frequent():
    """Test that LFU evicts least frequently used item when full."""
    cache = LFUCache(maxsize=2)
    cache['a'] = 1
    cache['b'] = 2
    cache['c'] = 3
    assert 'a' not in cache or 'b' not in cache
    assert 'c' in cache

def test_lfu_setitem_maxsize_one():
    """Test LFU with maxsize=1."""
    cache = LFUCache(maxsize=1)
    cache['x'] = 10
    assert len(cache) == 1
    assert cache['x'] == 10
    cache['y'] = 20
    assert len(cache) == 1
    assert cache['y'] == 20
    assert 'x' not in cache

def test_lfu_setitem_empty_cache():
    """Test setitem on empty cache."""
    cache = LFUCache(maxsize=3)
    assert len(cache) == 0
    cache['first'] = 100
    assert len(cache) == 1
    assert cache['first'] == 100

def test_lfu_setitem_multiple_items_same_frequency():
    """Test eviction when multiple items have same frequency."""
    cache = LFUCache(maxsize=3)
    cache['a'] = 1
    cache['b'] = 2
    cache['c'] = 3
    cache['d'] = 4
    assert len(cache) == 3
    assert 'd' in cache
    assert 'a' not in cache or 'b' not in cache or 'c' not in cache

def test_lfu_setitem_after_get_operations():
    """Test that get operations affect which item gets evicted."""
    cache = LFUCache(maxsize=3)
    cache['a'] = 1
    cache['b'] = 2
    cache['c'] = 3
    _ = cache['a']
    _ = cache['a']
    cache['d'] = 4
    assert 'a' in cache
    assert 'd' in cache
    assert 'b' not in cache or 'c' not in cache

def test_lfu_setitem_boundary_maxsize():
    """Test setitem behavior at exact maxsize boundary."""
    cache = LFUCache(maxsize=2)
    cache['a'] = 1
    cache['b'] = 2
    _ = cache['a']
    cache['c'] = 3
    assert len(cache) == 2
    assert 'a' in cache
    assert 'c' in cache
    assert 'b' not in cache
