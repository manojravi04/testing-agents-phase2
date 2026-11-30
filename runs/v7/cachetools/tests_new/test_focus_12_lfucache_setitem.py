import pytest
from cachetools import LFUCache


def test_lfu_setitem_updates_counter():
    """Test that __setitem__ updates the counter when inserting items."""
    cache = LFUCache(maxsize=2)
    
    cache[1] = 10
    # After setting item 1, counter[1] should be 1 (or 0 depending on implementation)
    assert len(cache) == 1
    assert cache[1] == 10


def test_lfu_setitem_multiple_items():
    """Test counter behavior with multiple items being set."""
    cache = LFUCache(maxsize=3)
    
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    
    assert len(cache) == 3
    assert cache[1] == 1
    assert cache[2] == 2
    assert cache[3] == 3


def test_lfu_setitem_evicts_lfu():
    """Test that least frequently used items are evicted when cache is full."""
    cache = LFUCache(maxsize=2)
    
    cache[1] = 1  # counter[1] = 1
    cache[2] = 2  # counter[2] = 1
    
    # Now add item 3, which should evict item 1 (or 2, both have same frequency)
    cache[3] = 3
    
    assert len(cache) == 2
    assert 3 in cache
    # One of the original items should be evicted


def test_lfu_setitem_after_access():
    """Test that accessing items affects their frequency."""
    cache = LFUCache(maxsize=2)
    
    cache[1] = 1  # Insert 1
    cache[2] = 2  # Insert 2
    
    # Access item 1, which should increase its frequency
    _ = cache[1]
    
    # Now add item 3, item 2 should be evicted (lower frequency)
    cache[3] = 3
    
    assert len(cache) == 2
    assert 1 in cache
    assert 3 in cache
    assert 2 not in cache


def test_lfu_setitem_empty_cache():
    """Test __setitem__ on an empty cache."""
    cache = LFUCache(maxsize=2)
    
    cache[1] = 100
    assert len(cache) == 1
    assert cache[1] == 100


def test_lfu_setitem_at_maxsize():
    """Test __setitem__ when cache is at maximum size."""
    cache = LFUCache(maxsize=2)
    
    cache[1] = 1
    cache[2] = 2
    assert len(cache) == 2
    
    # Adding another item should evict the least frequently used
    cache[3] = 3
    
    assert len(cache) == 2
    assert 3 in cache


def test_lfu_setitem_same_key_overwrite():
    """Test __setitem__ with the same key (overwrite)."""
    cache = LFUCache(maxsize=2)
    
    cache[1] = 1
    cache[1] = 2  # Overwrite with new value
    
    assert len(cache) == 1
    assert cache[1] == 2


def test_lfu_setitem_maxsize_one():
    """Test __setitem__ with maxsize=1."""
    cache = LFUCache(maxsize=1)
    
    cache[1] = 1
    assert len(cache) == 1
    assert cache[1] == 1
    
    cache[2] = 2
    assert len(cache) == 1
    assert 2 in cache
    assert 1 not in cache