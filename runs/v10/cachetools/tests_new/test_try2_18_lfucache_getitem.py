import pytest
from cachetools import LFUCache

def test_lfu_getitem_maxsize_one():
    """Test LFU cache with maxsize=1 - only one item can exist at a time."""
    cache = LFUCache(maxsize=1)
    cache[1] = 100
    assert cache[1] == 100
    cache[2] = 200
    assert cache[2] == 200
    with pytest.raises(KeyError):
        _ = cache[1]

def test_lfu_getitem_same_frequency_eviction_order():
    """Test eviction when multiple keys have same frequency - oldest should be evicted."""
    cache = LFUCache(maxsize=2)
    cache[1] = 100
    _ = cache[1]
    cache[2] = 200
    _ = cache[2]
    cache[3] = 300
    assert cache[2] == 200
    assert cache[3] == 300
    with pytest.raises(KeyError):
        _ = cache[1]

def test_lfu_getitem_many_accesses():
    """Test with many accesses to determine correct eviction based on frequency."""
    cache = LFUCache(maxsize=3)
    cache[1] = 100
    _ = cache[1]
    _ = cache[1]
    _ = cache[1]
    cache[2] = 200
    _ = cache[2]
    cache[3] = 300
    _ = cache[3]
    cache[4] = 400
    _ = cache[4]
    assert cache[4] == 400
    assert cache[1] == 100
    with pytest.raises(KeyError):
        _ = cache[2]

def test_lfu_getitem_access_before_eviction():
    """Test that accessing a key increments counter even if it will be evicted."""
    cache = LFUCache(maxsize=2)
    cache[1] = 100
    _ = cache[1]
    _ = cache[1]
    cache[2] = 200
    _ = cache[2]
    cache[3] = 300
    assert cache[1] == 100
    assert cache[3] == 300
    with pytest.raises(KeyError):
        _ = cache[2]

def test_lfu_getitem_cache_size_after_operations():
    """Test cache size after various operations."""
    cache = LFUCache(maxsize=3)
    cache[1] = 100
    cache[2] = 200
    cache[3] = 300
    assert len(cache) == 3
    _ = cache[1]
    _ = cache[2]
    assert len(cache) == 3
    cache[4] = 400
    assert len(cache) == 3
    assert cache[4] == 400
    with pytest.raises(KeyError):
        _ = cache[1]

def test_lfu_getitem_repeated_eviction():
    """Test repeated eviction with different frequencies."""
    cache = LFUCache(maxsize=2)
    for i in range(5):
        cache[i] = i * 100
        _ = cache[i]
    assert len(cache) == 2
    assert 3 in cache
    assert 4 in cache
    with pytest.raises(KeyError):
        _ = cache[0]

def test_lfu_getitem_boundary_size():
    """Test cache behavior at exact boundary of maxsize."""
    cache = LFUCache(maxsize=3)
    cache[1] = 100
    cache[2] = 200
    cache[3] = 300
    assert len(cache) == 3
    _ = cache[1]
    cache[4] = 400
    assert len(cache) == 3
    assert cache[4] == 400
    with pytest.raises(KeyError):
        _ = cache[2]
