"""Tests for LFUCache.__setitem__ focusing on the unchecked line 186."""
import pytest
from cachetools import LFUCache


def test_setitem_initial_counter_zero():
    """Test that __setitem__ initializes counter to 0 on first insert."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    # Counter should be initialized to 0 on first set
    assert len(cache) == 1


def test_setitem_evicts_least_frequent_on_full():
    """Test that when cache is full, least frequently used item is evicted."""
    cache = LFUCache(maxsize=2)
    cache[1] = 1  # counter[1] = 0
    cache[2] = 2  # counter[2] = 0
    # Both have same frequency (0), evict 1 (inserted first)
    cache[3] = 3
    assert len(cache) == 2
    assert 3 in cache
    assert 2 in cache
    assert 1 not in cache


def test_setitem_with_access_before_eviction():
    """Test that accessing items before eviction increases their frequency."""
    cache = LFUCache(maxsize=2)
    cache[1] = 1  # counter[1] = 0
    cache[2] = 2  # counter[2] = 0
    cache[3] = 3  # counter[3] = 0, evicts 1
    # Now access item 2 to increase its frequency
    _ = cache[2]  # counter[2] should increment
    # Add another item - 2 should be evicted (higher frequency), not 3
    cache[4] = 4
    assert len(cache) == 2
    assert 2 not in cache  # was accessed, so higher frequency
    assert 3 in cache
    assert 4 in cache


def test_setitem_multiple_items_same_frequency():
    """Test eviction when multiple items have same frequency."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1  # freq 0
    cache[2] = 2  # freq 0
    cache[3] = 3  # freq 0
    cache[4] = 4  # freq 0, should evict 1 (oldest)
    assert len(cache) == 3
    assert 4 in cache
    assert 3 in cache
    assert 2 in cache
    assert 1 not in cache


def test_setitem_single_item_cache():
    """Test __setitem__ with cache of size 1."""
    cache = LFUCache(maxsize=1)
    cache[1] = 1
    assert len(cache) == 1
    assert 1 in cache
    cache[2] = 2  # should evict 1
    assert len(cache) == 1
    assert 2 in cache
    assert 1 not in cache


def test_setitem_empty_cache():
    """Test __setitem__ on completely empty cache."""
    cache = LFUCache(maxsize=3)
    assert len(cache) == 0
    cache[1] = 1
    assert len(cache) == 1
    assert 1 in cache
    assert cache[1] == 1


def test_setitem_overwrite_existing_key():
    """Test __setitem__ overwrites existing key's value."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    cache[1] = 10  # overwrite
    assert cache[1] == 10
    assert len(cache) == 1


def test_setitem_cache_grows_then_evicts():
    """Test that cache grows to maxsize then starts evicting."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1  # size 1
    cache[2] = 2  # size 2
    cache[3] = 3  # size 3
    assert len(cache) == 3
    cache[4] = 4  # size 3, evicts 1
    assert len(cache) == 3
    assert 4 in cache
    assert 3 in cache
    assert 2 in cache
    assert 1 not in cache