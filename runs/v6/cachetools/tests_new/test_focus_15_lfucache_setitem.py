import pytest
from cachetools import LFUCache

def test_lfu_setitem_single_item():
    """Test setting a single item in LFU cache."""
    cache = LFUCache(maxsize=2)
    cache['key'] = 'value'
    assert len(cache) == 1
    assert cache['key'] == 'value'

def test_lfu_setitem_multiple_items():
    """Test setting multiple items and verifying cache size."""
    cache = LFUCache(maxsize=3)
    cache['a'] = 1
    cache['b'] = 2
    cache['c'] = 3
    assert len(cache) == 3
    assert cache['a'] == 1
    assert cache['b'] == 2
    assert cache['c'] == 3

def test_lfu_setitem_evicts_least_frequent():
    """Test that LFU cache evicts least frequently used items when full."""
    cache = LFUCache(maxsize=2)
    cache['a'] = 1
    cache['b'] = 2
    cache['c'] = 3
    assert len(cache) == 2
    assert 'c' in cache
    assert len(cache) < 3

def test_lfu_setitem_empty_cache():
    """Test setting items in an empty cache."""
    cache = LFUCache(maxsize=5)
    cache['x'] = 10
    assert len(cache) == 1
    assert cache['x'] == 10
    cache['y'] = 20
    assert len(cache) == 2
    assert cache['y'] == 20

def test_lfu_setitem_maxsize_boundary():
    """Test behavior when cache is exactly at maxsize."""
    cache = LFUCache(maxsize=3)
    cache['one'] = 1
    cache['two'] = 2
    cache['three'] = 3
    assert len(cache) == 3
    cache['four'] = 4
    assert len(cache) == 3
    assert 'four' in cache

def test_lfu_setitem_with_different_frequencies():
    """Test LFU eviction with items having different frequencies."""
    cache = LFUCache(maxsize=3)
    cache['a'] = 1
    cache['b'] = 2
    cache['c'] = 3
    cache['a']
    cache['a']
    cache['d'] = 4
    assert len(cache) == 3
    assert 'd' in cache
    assert 'a' in cache

def test_lfu_setitem_single_item_cache():
    """Test LFU cache with maxsize of 1."""
    cache = LFUCache(maxsize=1)
    cache['only'] = 1
    assert len(cache) == 1
    cache['only']
    cache['new'] = 2
    assert len(cache) == 1
    assert 'new' in cache
    assert 'only' not in cache
