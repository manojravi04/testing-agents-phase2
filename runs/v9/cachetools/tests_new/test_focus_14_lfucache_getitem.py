import pytest
from cachetools import LFUCache

def test_lfu_getitem_edge_case_single_item():
    """Test LFU behavior with single item in cache."""
    cache = LFUCache(maxsize=1)
    cache[1] = 1
    _ = cache[1]
    _ = cache[1]
    _ = cache[1]
    cache[2] = 2
    assert 1 not in cache
    assert 2 in cache
    assert cache[2] == 2

def test_lfu_getitem_tie_breaking():
    """Test tie-breaking when multiple items have same frequency."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    cache[4] = 4
    assert len(cache) == 3
    assert 1 in cache or 2 in cache or 3 in cache

def test_lfu_getitem_empty_cache_access():
    """Test accessing a key that doesn't exist raises KeyError."""
    cache = LFUCache(maxsize=3)
    with pytest.raises(KeyError):
        _ = cache[1]

def test_lfu_getitem_after_insertion():
    """Test that newly inserted items can be accessed."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    _ = cache[1]
    _ = cache[2]
    cache[3] = 3
    assert 1 in cache
    assert 2 in cache
    assert 3 in cache
    assert len(cache) == 3

def test_lfu_getitem_frequency_affects_eviction_order():
    """Test that higher frequency items are not evicted first."""
    cache = LFUCache(maxsize=2)
    cache[1] = 1
    cache[2] = 2
    _ = cache[1]
    _ = cache[1]
    _ = cache[1]
    cache[3] = 3
    assert 2 not in cache
    assert 1 in cache
    assert 3 in cache

def test_lfu_getitem_full_cache_eviction():
    """Test eviction behavior when cache is at maxsize."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    cache[4] = 4
    assert len(cache) == 3
    assert 1 in cache or 2 in cache or 3 in cache
    assert 4 in cache
