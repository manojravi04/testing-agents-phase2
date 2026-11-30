import pytest
from cachetools import LFUCache

def test_lfu_getitem_maxsize_one():
    """Test LFU cache with maxsize=1 edge case."""
    cache = LFUCache(maxsize=1)
    cache[1] = 100
    value = cache[1]
    assert value == 100
    assert len(cache) == 1

def test_lfu_getitem_multiple_evictions():
    """Test multiple evictions with longer sequence of operations."""
    cache = LFUCache(maxsize=3)
    cache[1] = 10
    cache[2] = 20
    cache[3] = 30
    cache[1]
    cache[1]
    cache[1]
    cache[2]
    cache[4] = 40
    assert 3 not in cache
    assert 1 in cache
    assert 2 in cache
    assert 4 in cache

def test_lfu_getitem_access_after_insertion():
    """Test counter increment happens after successful insertion."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    value = cache[1]
    assert value == 10
    assert 1 in cache

def test_lfu_getitem_access_nonexistent_key_raises():
    """Test that accessing a key that was evicted raises KeyError."""
    cache = LFUCache(maxsize=1)
    cache[1] = 100
    cache[1]
    cache[2] = 200
    with pytest.raises(KeyError):
        cache[1]

def test_lfu_getitem_access_pattern_multiple_items():
    """Test counter increments correctly across multiple items."""
    cache = LFUCache(maxsize=4)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    cache[4] = 4
    cache[1]
    cache[1]
    cache[2]
    cache[3]
    cache[4]
    cache[5] = 5
    assert 1 in cache
    assert 5 in cache
    assert len(cache) == 4

def test_lfu_getitem_empty_cache_insertion():
    """Test counter increment on first access after insertion."""
    cache = LFUCache(maxsize=2)
    cache[1] = 100
    cache[2] = 200
    value = cache[1]
    assert value == 100
    value = cache[2]
    assert value == 200
    cache[3] = 300
    assert len(cache) == 2
    assert 3 in cache

def test_lfu_getitem_alternating_accesses():
    """Test counter behavior with alternating access patterns."""
    cache = LFUCache(maxsize=3)
    cache[1] = 10
    cache[2] = 20
    cache[3] = 30
    cache[1]
    cache[2]
    cache[3]
    cache[1]
    cache[2]
    cache[3]
    cache[4] = 40
    assert 4 in cache
    assert len(cache) == 3
    assert 1 not in cache or 2 not in cache or 3 not in cache
