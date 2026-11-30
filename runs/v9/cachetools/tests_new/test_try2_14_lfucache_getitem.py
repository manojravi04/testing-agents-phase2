import pytest
from cachetools import LFUCache

def test_lfu_getitem_frequency_accumulation():
    """Test that frequency accumulates correctly with multiple accesses."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    _ = cache[1]
    _ = cache[1]
    _ = cache[2]
    cache[3] = 30
    assert 1 in cache
    assert 2 not in cache
    assert 3 in cache

def test_lfu_getitem_frequency_tie_breaking():
    """Test that items with equal frequency are broken by access order."""
    cache = LFUCache(maxsize=2)
    cache[1] = 1
    cache[2] = 2
    _ = cache[1]
    cache[3] = 3
    assert 1 in cache
    assert 2 not in cache
    assert 3 in cache

def test_lfu_getitem_cache_size_one():
    """Test LFU behavior with cache size of exactly 1."""
    cache = LFUCache(maxsize=1)
    cache[1] = 1
    _ = cache[1]
    _ = cache[1]
    _ = cache[1]
    cache[2] = 2
    assert 1 not in cache
    assert 2 in cache
    assert cache[2] == 2

def test_lfu_getitem_repeated_access_same_item():
    """Test that repeated access to same item increases frequency."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    for _ in range(5):
        _ = cache[1]
    cache[4] = 4
    cache[5] = 5
    assert 1 in cache
    assert 2 not in cache
    assert 3 not in cache
    assert 4 in cache
    assert 5 in cache

def test_lfu_getitem_alternating_access():
    """Test frequency tracking with alternating access patterns."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    _ = cache[1]
    _ = cache[2]
    _ = cache[3]
    cache[4] = 4
    assert len(cache) == 3
    assert 4 in cache

def test_lfu_getitem_insertion_without_access():
    """Test that newly inserted items start with frequency 1."""
    cache = LFUCache(maxsize=2)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    assert len(cache) == 2
    assert 3 in cache

def test_lfu_getitem_access_after_insertion():
    """Test that accessing an item after insertion increases its frequency."""
    cache = LFUCache(maxsize=2)
    cache[1] = 1
    cache[2] = 2
    _ = cache[1]
    cache[3] = 3
    assert len(cache) == 2
    assert 1 in cache
