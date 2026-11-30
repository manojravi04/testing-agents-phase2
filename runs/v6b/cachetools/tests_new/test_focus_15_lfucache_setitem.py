import pytest
from cachetools import LFUCache


def test_lfu_setitem_initial_capacity():
    """Test that __setitem__ adds items without exceeding maxsize."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    assert len(cache) == 3
    assert cache[1] == 1
    assert cache[2] == 2
    assert cache[3] == 3


def test_lfu_setitem_eviction_when_full():
    """Test that __setitem__ evicts least frequently used item when cache is full."""
    cache = LFUCache(maxsize=2)
    # Add items - they all have frequency 1 after insertion
    cache[1] = 1
    cache[2] = 2
    # Cache is full, add new item - should evict one of 1 or 2
    cache[3] = 3
    assert len(cache) == 2
    assert 3 in cache
    # At least one of 1 or 2 should be evicted (they have same frequency)
    assert (1 not in cache) or (2 not in cache)


def test_lfu_setitem_frequency_increases_on_access():
    """Test that accessing items increases their frequency for proper eviction."""
    cache = LFUCache(maxsize=2)
    cache[1] = 1
    cache[2] = 2
    # Access item 1 multiple times to increase its frequency
    cache[1]
    cache[1]
    # Now item 1 has higher frequency than item 2
    cache[3] = 3
    assert len(cache) == 2
    # Item 1 should still be in cache (higher frequency), item 2 evicted
    assert 1 in cache
    assert 2 not in cache
    assert 3 in cache


def test_lfu_setitem_update_existing_key():
    """Test that updating existing key increases its frequency."""
    cache = LFUCache(maxsize=2)
    cache[1] = 1
    cache[2] = 2
    # Update item 1 - should increase its frequency
    cache[1] = 10
    # Access item 1 again to further increase frequency
    cache[1]
    # Now item 1 has higher frequency than item 2
    cache[3] = 3
    assert len(cache) == 2
    assert 1 in cache
    assert 2 not in cache
    assert cache[1] == 10


def test_lfu_setitem_multiple_items_same_frequency():
    """Test eviction behavior when multiple items have same frequency."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    # All items have frequency 1
    cache[4] = 4
    # Cache is full, should evict one of 1, 2, or 3
    assert len(cache) == 3
    assert 4 in cache
    # At least one of 1, 2, 3 should be evicted
    assert (1 not in cache) or (2 not in cache) or (3 not in cache)


def test_lfu_setitem_with_zero_maxsize():
    """Test that cache with zero maxsize rejects all items."""
    cache = LFUCache(maxsize=0)
    with pytest.raises(ValueError):
        cache[1] = 1


def test_lfu_setitem_with_one_maxsize():
    """Test cache with maxsize=1 only keeps one item."""
    cache = LFUCache(maxsize=1)
    cache[1] = 1
    assert len(cache) == 1
    assert 1 in cache
    cache[2] = 2
    assert len(cache) == 1
    assert 2 in cache
    assert 1 not in cache


def test_lfu_setitem_access_without_set():
    """Test that accessing existing item increases its frequency."""
    cache = LFUCache(maxsize=2)
    cache[1] = 1
    cache[2] = 2
    # Access item 1 multiple times without setting new value
    cache[1]
    cache[1]
    cache[1]
    # Item 1 should have much higher frequency than item 2
    cache[3] = 3
    assert len(cache) == 2
    assert 1 in cache
    assert 2 not in cache
    assert 3 in cache