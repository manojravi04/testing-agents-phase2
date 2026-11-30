import pytest
from cachetools import LFUCache

def test_lfu_setitem_counter_tracks_retrievals():
    """Test that counter correctly tracks item retrievals for eviction decisions."""
    cache = LFUCache(maxsize=3)
    cache[1] = 100
    cache[2] = 200
    cache[3] = 300
    _ = cache[1]
    _ = cache[1]
    _ = cache[1]
    cache[4] = 400
    assert len(cache) == 3
    assert 4 in cache
    assert 1 in cache

def test_lfu_setitem_counter_one_vs_many_retrievals():
    """Test eviction when one item has many retrievals vs others with few."""
    cache = LFUCache(maxsize=2)
    cache[1] = 100
    cache[2] = 200
    for _ in range(5):
        _ = cache[1]
    cache[3] = 300
    assert len(cache) == 2
    assert 3 in cache
    assert 1 in cache
    assert 2 not in cache

def test_lfu_setitem_counter_multiple_retrievals_same_item():
    """Test that multiple retrievals of same item increases its frequency."""
    cache = LFUCache(maxsize=3)
    cache[1] = 100
    cache[2] = 200
    cache[3] = 300
    _ = cache[2]
    _ = cache[2]
    _ = cache[2]
    cache[4] = 400
    assert len(cache) == 3
    assert 4 in cache
    assert 2 in cache

def test_lfu_setitem_counter_empty_cache_initial_set():
    """Test setting items in empty cache initializes them correctly."""
    cache = LFUCache(maxsize=5)
    cache[1] = 100
    assert len(cache) == 1
    assert 1 in cache
    assert cache[1] == 100

def test_lfu_setitem_counter_update_existing_vs_new():
    """Test that updating existing item vs adding new item affects frequency differently."""
    cache = LFUCache(maxsize=3)
    cache[1] = 100
    cache[2] = 200
    cache[3] = 300
    for _ in range(3):
        _ = cache[1]
    cache[1] = 101
    cache[4] = 400
    assert len(cache) == 3
    assert 4 in cache
    assert 1 in cache

def test_lfu_setitem_counter_boundary_single_item():
    """Test cache with single item - counter behavior at boundary."""
    cache = LFUCache(maxsize=1)
    cache[1] = 100
    assert len(cache) == 1
    for _ in range(5):
        _ = cache[1]
    cache[2] = 200
    assert len(cache) == 1
    assert 2 in cache
    assert 1 not in cache

def test_lfu_setitem_counter_sequence_of_sets_and_gets():
    """Test complex sequence of set and get operations."""
    cache = LFUCache(maxsize=4)
    cache[1] = 100
    cache[2] = 200
    cache[3] = 300
    cache[4] = 400
    _ = cache[2]
    _ = cache[2]
    _ = cache[2]
    _ = cache[3]
    _ = cache[3]
    cache[5] = 500
    assert len(cache) == 4
    assert 5 in cache
    assert 1 not in cache
    assert 2 in cache
    assert 3 in cache
    assert 4 in cache
