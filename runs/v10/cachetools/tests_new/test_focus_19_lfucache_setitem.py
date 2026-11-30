import pytest
from cachetools import LFUCache

def test_lfu_setitem_basic_add():
    """Test that setting an item in an empty cache adds it correctly."""
    cache = LFUCache(maxsize=5)
    cache[1] = 100
    assert len(cache) == 1
    assert cache[1] == 100
    assert 1 in cache

def test_lfu_setitem_multiple_items_no_eviction():
    """Test setting multiple items when cache has capacity."""
    cache = LFUCache(maxsize=5)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    assert len(cache) == 3
    assert 1 in cache
    assert 2 in cache
    assert 3 in cache

def test_lfu_setitem_eviction_least_frequently_used():
    """Test that LFU eviction removes least frequently used items first."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    assert len(cache) == 3
    _ = cache[2]
    cache[4] = 4
    assert len(cache) == 3
    assert 4 in cache
    assert 1 not in cache
    assert 2 in cache
    assert 3 in cache

def test_lfu_setitem_update_existing_key():
    """Test updating an existing key maintains cache size."""
    cache = LFUCache(maxsize=2)
    cache[1] = 1
    cache[2] = 2
    assert len(cache) == 2
    cache[1] = 100
    assert len(cache) == 2
    assert cache[1] == 100
    assert 2 in cache

def test_lfu_setitem_update_does_not_evict():
    """Test that updating an existing key does not trigger eviction."""
    cache = LFUCache(maxsize=2)
    cache[1] = 1
    cache[2] = 2
    assert len(cache) == 2
    cache[1] = 100
    assert len(cache) == 2
    assert 1 in cache
    assert 2 in cache

def test_lfu_setitem_at_boundary_maxsize():
    """Test behavior exactly at maxsize boundary."""
    cache = LFUCache(maxsize=1)
    cache[1] = 1
    assert len(cache) == 1
    cache[2] = 2
    assert len(cache) == 1
    assert 2 in cache
    assert 1 not in cache

def test_lfu_setitem_getsizeof_default():
    """Test with default getsizeof (size = number of items)."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    assert len(cache) == 2
    assert cache.currsize == 2

def test_lfu_setitem_sequential_eviction():
    """Test eviction pattern with sequential additions."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    assert len(cache) == 3
    cache[4] = 4
    assert len(cache) == 3
    assert 4 in cache
    assert 1 not in cache
    cache[5] = 5
    assert len(cache) == 3
    assert 5 in cache
    assert 2 not in cache
    assert 3 in cache
    assert 4 in cache
