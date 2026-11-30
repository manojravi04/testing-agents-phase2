import pytest
from cachetools import LFUCache

def test_lfu_getitem_multiple_accesses_before_eviction():
    """Multiple accesses should build up usage counter correctly."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    for _ in range(5):
        _ = cache[1]
    _ = cache[2]
    cache[3] = 30
    assert 1 in cache
    assert 3 in cache
    assert 2 not in cache

def test_lfu_getitem_access_after_eviction():
    """Accessing an evicted key should raise KeyError."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    _ = cache[1]
    _ = cache[1]
    cache[3] = 30
    with pytest.raises(KeyError):
        _ = cache[2]

def test_lfu_getitem_reaccess_evicted_key():
    """Re-accessing a key that was evicted should raise KeyError."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    for _ in range(3):
        _ = cache[1]
    cache[3] = 30
    with pytest.raises(KeyError):
        _ = cache[2]

def test_lfu_getitem_access_pattern_with_three_keys():
    """Test LFU behavior with three keys and varying access patterns."""
    cache = LFUCache(maxsize=3)
    cache[1] = 10
    cache[2] = 20
    cache[3] = 30
    for _ in range(10):
        _ = cache[1]
    for _ in range(5):
        _ = cache[2]
    for _ in range(2):
        _ = cache[3]
    cache[4] = 40
    assert 1 in cache
    assert 2 in cache
    assert 4 in cache
    assert 3 not in cache

def test_lfu_getitem_fresh_key_vs_used_key():
    """A fresh key should not be evicted if existing keys have higher usage."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    for _ in range(5):
        _ = cache[1]
    _ = cache[2]
    cache[3] = 30
    assert 1 in cache
    assert 3 in cache
    assert 2 not in cache

def test_lfu_getitem_empty_cache_access():
    """Accessing a non-existent key in empty cache should raise KeyError."""
    cache = LFUCache(maxsize=2)
    with pytest.raises(KeyError):
        _ = cache[1]
