import pytest
from cachetools import LFUCache

def test_lfu_getitem_existing_key_returns_value():
    """Test that __getitem__ returns the stored value for an existing key."""
    cache = LFUCache(maxsize=3)
    cache[1] = 10
    result = cache[1]
    assert result == 10

def test_lfu_getitem_frequency_increments_on_access():
    """Test that accessing a key increments its frequency counter."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    cache[1]
    cache[1]
    cache[1]
    cache[2]
    cache[3] = 30
    assert 1 in cache
    assert 2 not in cache
    assert 3 in cache

def test_lfu_getitem_frequency_breaks_tie():
    """Test that higher frequency breaks tie in eviction."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    cache[1]
    cache[1]
    cache[1]
    cache[3] = 30
    assert 1 in cache
    assert 2 not in cache
    assert 3 in cache

def test_lfu_getitem_minimal_cache_size():
    """Test LFU cache with minimal size of 1."""
    cache = LFUCache(maxsize=1)
    cache[1] = 10
    assert 1 in cache
    assert cache[1] == 10
    cache[2] = 20
    assert 2 in cache
    assert 1 not in cache

def test_lfu_getitem_many_accesses_same_key():
    """Test that many accesses to same key makes it most frequent."""
    cache = LFUCache(maxsize=3)
    cache[1] = 10
    cache[2] = 20
    cache[3] = 30
    for _ in range(5):
        cache[1]
    cache[4] = 40
    assert 1 in cache
    assert 2 not in cache
    assert 3 not in cache
    assert 4 in cache

def test_lfu_getitem_three_items_two_frequent():
    """Test eviction with three items where two are frequent."""
    cache = LFUCache(maxsize=3)
    cache[1] = 10
    cache[2] = 20
    cache[3] = 30
    cache[1]
    cache[1]
    cache[1]
    cache[2]
    cache[2]
    cache[2]
    cache[4] = 40
    assert 1 in cache
    assert 2 in cache
    assert 3 not in cache
    assert 4 in cache

def test_lfu_getitem_initial_access_sets_frequency():
    """Test that initial access (via __setitem__) sets frequency to 1."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    cache[3] = 30
    assert 1 in cache
    assert 2 not in cache
    assert 3 in cache
