import pytest
from cachetools import LFUCache

def test_lfu_setitem_basic():
    """Test basic __setitem__ behavior with maxsize=3."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    assert len(cache) == 2
    assert cache[1] == 1
    assert cache[2] == 2

def test_lfu_setitem_with_get_before_eviction():
    """Test that getting items increases their frequency before eviction."""
    cache = LFUCache(maxsize=2)
    cache[1] = 1
    cache[2] = 2
    assert len(cache) == 2
    _ = cache[1]
    cache[3] = 3
    assert len(cache) == 2
    assert 1 in cache
    assert 3 in cache
    assert 2 not in cache

def test_lfu_setitem_empty_cache():
    """Test __setitem__ on empty cache."""
    cache = LFUCache(maxsize=2)
    assert len(cache) == 0
    cache[1] = 1
    assert len(cache) == 1
    assert cache[1] == 1

def test_lfu_setitem_single_item():
    """Test __setitem__ with single item cache."""
    cache = LFUCache(maxsize=1)
    cache[1] = 1
    assert len(cache) == 1
    assert cache[1] == 1
    cache[2] = 2
    assert len(cache) == 1
    assert 2 in cache
    assert 1 not in cache

def test_lfu_setitem_update_existing_key():
    """Test __setitem__ when updating an existing key."""
    cache = LFUCache(maxsize=2)
    cache[1] = 1
    cache[1] = 2
    assert len(cache) == 1
    assert cache[1] == 2

def test_lfu_setitem_multiple_gets():
    """Test that multiple gets increase frequency before eviction."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    _ = cache[1]
    _ = cache[1]
    _ = cache[2]
    cache[4] = 4
    assert len(cache) == 3
    assert 1 in cache
    assert 2 in cache
    assert 4 in cache
    assert 3 not in cache

def test_lfu_setitem_boundary_exact_capacity():
    """Test __setitem__ when cache is exactly at capacity."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    assert len(cache) == 3
    cache[4] = 4
    assert len(cache) == 3
    assert 4 in cache
