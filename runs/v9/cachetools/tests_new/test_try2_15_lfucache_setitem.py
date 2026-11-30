"""Tests for LFUCache.__setitem__ focusing on edge cases and longer sequences."""
import pytest
from cachetools import LFUCache

def test_setitem_long_sequence_with_frequency_changes():
    """Test with longer sequence where frequency changes matter for eviction."""
    cache = LFUCache(maxsize=4)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    cache[4] = 4
    _ = cache[1]
    _ = cache[1]
    _ = cache[1]
    _ = cache[2]
    cache[5] = 5
    assert len(cache) == 4
    assert 5 in cache
    assert 1 in cache
    assert 2 in cache
    assert 3 not in cache or 4 not in cache

def test_setitem_with_repeated_accesses():
    """Test with many repeated accesses to the same item."""
    cache = LFUCache(maxsize=5)
    for i in range(1, 6):
        cache[i] = i
    for _ in range(5):
        _ = cache[1]
    for _ in range(2):
        _ = cache[2]
    cache[6] = 6
    assert len(cache) == 5
    assert 6 in cache
    assert 1 in cache
    assert 2 in cache
    assert 3 not in cache

def test_setitem_with_get_after_set():
    """Test that getting an item after setting increases its frequency."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    val = cache[1]
    assert val == 1
    cache[4] = 4
    assert len(cache) == 3
    assert 4 in cache
    assert 1 in cache
    assert 2 not in cache or 3 not in cache

def test_setitem_cache_at_exact_capacity():
    """Test cache behavior when exactly at capacity before new insert."""
    cache = LFUCache(maxsize=2)
    cache[1] = 1
    cache[2] = 2
    assert len(cache) == 2
    cache[3] = 3
    assert len(cache) == 2
    assert 3 in cache
    assert 1 in cache or 2 in cache
    assert 1 not in cache or 2 not in cache

def test_setitem_with_many_items_then_access():
    """Test with many items inserted then some accessed."""
    cache = LFUCache(maxsize=10)
    for i in range(1, 11):
        cache[i] = i
    _ = cache[1]
    _ = cache[1]
    _ = cache[2]
    _ = cache[2]
    _ = cache[3]
    _ = cache[3]
    cache[11] = 11
    assert len(cache) == 10
    assert 11 in cache
    assert 1 in cache
    assert 2 in cache
    assert 3 in cache
    assert 4 not in cache

def test_setitem_with_different_value_types():
    """Test __setitem__ with different value types."""
    cache = LFUCache(maxsize=3)
    cache[1] = 'string'
    cache[2] = 123
    cache[3] = [1, 2, 3]
    _ = cache[1]
    cache[4] = 4.5
    assert len(cache) == 3
    assert 4 in cache
    assert 1 in cache
    assert 2 not in cache or 3 not in cache

def test_setitem_with_negative_and_zero_keys():
    """Test __setitem__ with negative and zero keys."""
    cache = LFUCache(maxsize=3)
    cache[-1] = -1
    cache[0] = 0
    cache[1] = 1
    _ = cache[0]
    cache[2] = 2
    assert len(cache) == 3
    assert 2 in cache
    assert 0 in cache
    assert 1 not in cache or -1 not in cache
