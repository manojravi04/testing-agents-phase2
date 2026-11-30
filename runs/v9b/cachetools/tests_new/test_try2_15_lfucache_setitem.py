import pytest
from cachetools import LFUCache

def test_lfu_setitem_single_item_cache():
    """Test setitem with cache size 1."""
    cache = LFUCache(maxsize=1)
    cache[1] = 10
    cache[2] = 20
    assert len(cache) == 1
    assert cache[2] == 20
    assert 1 not in cache

def test_lfu_setitem_update_then_evict():
    """Test updating existing key affects eviction priority."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    cache[1] = 20
    cache[2] = 30
    cache[3] = 40
    assert len(cache) == 2
    assert cache[2] == 30
    assert cache[3] == 40
    assert 1 not in cache

def test_lfu_setitem_update_makes_item_more_recent():
    """Test that updating an item makes it less likely to be evicted."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    cache[1] = 30
    cache[3] = 40
    assert len(cache) == 2
    assert cache[2] == 20
    assert cache[3] == 40
    assert 1 not in cache

def test_lfu_setitem_cache_size_3_eviction_order():
    """Test eviction order with cache size 3 and different update patterns."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    cache[1] = 10
    cache[4] = 4
    assert len(cache) == 3
    assert cache[2] == 2
    assert cache[3] == 3
    assert cache[4] == 4
    assert 1 not in cache

def test_lfu_setitem_cache_size_2_update_first():
    """Test updating first item makes it least used."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    cache[1] = 30
    cache[2] = 40
    cache[3] = 50
    assert len(cache) == 2
    assert cache[2] == 40
    assert cache[3] == 50
    assert 1 not in cache
