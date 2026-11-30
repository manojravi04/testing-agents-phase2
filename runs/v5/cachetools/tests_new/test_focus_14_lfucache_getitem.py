import pytest
from cachetools import LFUCache

def test_lfu_access_increments_frequency():
    """Test that accessing an item increments its frequency counter."""
    cache = LFUCache(maxsize=3)
    cache[1] = 10
    cache[2] = 20
    _ = cache[1]
    _ = cache[1]
    _ = cache[2]
    cache[3] = 30
    assert cache[1] == 10
    assert cache[3] == 30
    assert cache[2] not in cache

def test_lfu_key_error_on_missing():
    """Test that accessing a missing key raises KeyError."""
    cache = LFUCache(maxsize=3)
    with pytest.raises(KeyError):
        _ = cache[999]

def test_lfu_multiple_items_same_frequency():
    """Test eviction when items have the same access frequency."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    _ = cache[1]
    _ = cache[2]
    _ = cache[3]
    cache[4] = 4
    assert cache[4] == 4
    assert len(cache) == 3
    assert 1 not in cache or 2 not in cache or 3 not in cache
