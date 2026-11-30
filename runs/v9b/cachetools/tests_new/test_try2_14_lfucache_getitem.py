import pytest
from cachetools import LFUCache

def test_lfu_getitem_maxsize_one():
    """Test LFU behavior with maxsize=1."""
    cache = LFUCache(maxsize=1)
    cache[1] = 100
    assert cache[1] == 100
    assert len(cache) == 1
    _ = cache[1]
    _ = cache[1]
    cache[2] = 200
    assert cache[2] == 200
    assert 1 not in cache
    assert len(cache) == 1

def test_lfu_getitem_same_frequency_tie_breaking():
    """Test when multiple items have the same frequency."""
    cache = LFUCache(maxsize=3)
    cache[1] = 10
    cache[2] = 20
    cache[3] = 30
    cache[4] = 40
    assert cache[4] == 40
    assert len(cache) == 3
    assert 4 in cache

def test_lfu_getitem_frequency_determines_eviction():
    """Test that higher frequency items are protected from eviction."""
    cache = LFUCache(maxsize=2)
    cache[1] = 100
    cache[2] = 200
    _ = cache[1]
    _ = cache[1]
    _ = cache[1]
    cache[3] = 300
    assert cache[3] == 300
    assert 1 in cache
    assert 2 not in cache
    assert 3 in cache

def test_lfu_getitem_multiple_items_same_frequency():
    """Test eviction when multiple items share the lowest frequency."""
    cache = LFUCache(maxsize=3)
    cache[1] = 10
    cache[2] = 20
    cache[3] = 30
    _ = cache[1]
    cache[4] = 40
    assert cache[4] == 40
    assert 1 in cache
    assert 4 in cache
    assert len(cache) == 3

def test_lfu_getitem_getitem_after_many_operations():
    """Test getitem behavior after many add and access operations."""
    cache = LFUCache(maxsize=4)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    for _ in range(10):
        _ = cache[1]
    cache[4] = 4
    for _ in range(5):
        _ = cache[4]
    cache[5] = 5
    assert cache[5] == 5
    assert 1 in cache
    assert 3 in cache
    assert 4 in cache
    assert 5 in cache
    assert 2 not in cache

def test_lfu_getitem_access_nonexistent_key_raises():
    """Test that accessing a non-existent key raises KeyError."""
    cache = LFUCache(maxsize=2)
    with pytest.raises(KeyError):
        _ = cache[999]
    assert len(cache) == 0

def test_lfu_getitem_add_then_access_then_add():
    """Test the sequence: add, access, add - counter should be used for eviction."""
    cache = LFUCache(maxsize=2)
    cache[1] = 100
    for _ in range(7):
        _ = cache[1]
    cache[2] = 200
    for _ in range(7):
        _ = cache[2]
    cache[3] = 300
    assert cache[3] == 300
    assert len(cache) == 2
    assert 3 in cache
