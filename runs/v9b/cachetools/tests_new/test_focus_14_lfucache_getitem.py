import pytest
from cachetools import LFUCache

def test_lfu_getitem_increments_counter():
    """Test that __getitem__ increments the usage counter when key exists."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    _ = cache[1]
    _ = cache[2]
    _ = cache[2]
    cache[3] = 30
    assert cache[3] == 30
    assert 1 not in cache
    assert 2 in cache
    assert cache[2] == 20

def test_lfu_getitem_single_item_cache():
    """Test LFU behavior with single item."""
    cache = LFUCache(maxsize=1)
    cache[1] = 10
    _ = cache[1]
    _ = cache[1]
    _ = cache[1]
    cache[2] = 20
    assert cache[2] == 20
    assert 1 not in cache

def test_lfu_getitem_empty_cache_access_raises():
    """Test that accessing non-existent key raises KeyError."""
    cache = LFUCache(maxsize=2)
    with pytest.raises(KeyError):
        _ = cache[1]

def test_lfu_getitem_counter_affected_by_eviction():
    """Test that counter affects which item is evicted."""
    cache = LFUCache(maxsize=3)
    cache[1] = 10
    cache[2] = 20
    cache[3] = 30
    _ = cache[1]
    _ = cache[1]
    _ = cache[1]
    _ = cache[2]
    _ = cache[3]
    cache[4] = 40
    assert cache[4] == 40
    assert len(cache) == 3
    assert 1 in cache

def test_lfu_getitem_many_items_eviction_order():
    """Test eviction order with many items."""
    cache = LFUCache(maxsize=5)
    for i in range(1, 6):
        cache[i] = i * 10
    _ = cache[1]
    _ = cache[1]
    _ = cache[1]
    _ = cache[2]
    _ = cache[2]
    _ = cache[3]
    _ = cache[3]
    cache[6] = 60
    assert 6 in cache
    assert 4 not in cache or 5 not in cache
    assert 1 in cache
    assert 2 in cache
    assert 3 in cache
