import pytest
from cachetools import LFUCache

def test_lfu_getitem_exists_counter_increments():
    """Test that accessing an existing key increments its access counter."""
    cache = LFUCache(maxsize=2)
    cache[1] = 100
    cache[2] = 200
    _ = cache[1]
    _ = cache[2]
    _ = cache[1]
    cache[3] = 300
    assert cache[1] == 100
    assert cache[3] == 300
    with pytest.raises(KeyError):
        _ = cache[2]

def test_lfu_getitem_new_key_counter_initialization():
    """Test that accessing a newly added key initializes and increments counter."""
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

def test_lfu_getitem_multiple_accesses_determines_eviction():
    """Test that multiple accesses to different keys affects eviction order."""
    cache = LFUCache(maxsize=2)
    cache[1] = 100
    _ = cache[1]
    _ = cache[1]
    _ = cache[1]
    cache[2] = 200
    _ = cache[2]
    cache[3] = 300
    _ = cache[3]
    assert cache[3] == 300
    with pytest.raises(KeyError):
        _ = cache[2]

def test_lfu_getitem_counter_after_eviction():
    """Test that counter is maintained correctly after eviction."""
    cache = LFUCache(maxsize=2)
    cache[1] = 100
    _ = cache[1]
    cache[2] = 200
    _ = cache[2]
    cache[3] = 300
    _ = cache[3]
    _ = cache[3]
    cache[4] = 400
    assert cache[3] == 300
    assert cache[4] == 400
    with pytest.raises(KeyError):
        _ = cache[2]

def test_lfu_getitem_empty_cache():
    """Test behavior with empty cache."""
    cache = LFUCache(maxsize=1)
    with pytest.raises(KeyError):
        _ = cache[1]
    cache[1] = 100
    assert cache[1] == 100

def test_lfu_getitem_single_item_cache():
    """Test behavior with cache containing single item."""
    cache = LFUCache(maxsize=1)
    cache[1] = 100
    _ = cache[1]
    _ = cache[1]
    assert cache[1] == 100

def test_lfu_getitem_full_cache_boundary():
    """Test behavior at exact maxsize boundary."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    assert 1 in cache
    assert 2 in cache
    assert 3 in cache
    _ = cache[1]
    _ = cache[2]
    _ = cache[3]
    cache[4] = 4
    assert 1 not in cache
    assert 2 in cache
    assert 3 in cache
    assert 4 in cache

def test_lfu_getitem_get_method_consistency():
    """Test that get() method is consistent with __getitem__ for LFU tracking."""
    cache = LFUCache(maxsize=2)
    cache[1] = 100
    cache[2] = 200
    val = cache.get(1)
    assert val == 100
    _ = cache[1]
    cache[3] = 300
    assert cache[1] == 100
    assert cache[3] == 300
    with pytest.raises(KeyError):
        _ = cache[2]
