import pytest
from cachetools import LFUCache

def test_lfu_getitem_with_initially_empty_cache():
    """Test __getitem__ on empty cache raises KeyError."""
    cache = LFUCache(maxsize=3)
    with pytest.raises(KeyError):
        cache[1]

def test_lfu_getitem_single_item_cache():
    """Test __getitem__ with a single item cache."""
    cache = LFUCache(maxsize=1)
    cache[1] = 10
    assert cache[1] == 10
    assert cache[1] == 10
    cache[2] = 20
    assert cache[2] == 20
    assert 1 not in cache

def test_lfu_getitem_frequency_tiebreak():
    """Test that when frequencies are equal, behavior is consistent."""
    cache = LFUCache(maxsize=3)
    cache[1] = 10
    cache[2] = 20
    _ = cache[1]
    _ = cache[2]
    cache[3] = 30
    assert 3 in cache
    assert len(cache) == 2

def test_lfu_getitem_multiple_accesses():
    """Test that multiple accesses to same item increase its frequency."""
    cache = LFUCache(maxsize=3)
    cache[1] = 10
    cache[2] = 20
    cache[3] = 30
    _ = cache[1]
    _ = cache[1]
    _ = cache[1]
    _ = cache[1]
    _ = cache[2]
    _ = cache[3]
    cache[4] = 40
    assert 4 in cache
    assert 1 in cache

def test_lfu_getitem_after_eviction():
    """Test that evicted items cannot be accessed."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    _ = cache[1]
    cache[3] = 30
    with pytest.raises(KeyError):
        cache[2]
    assert cache[1] == 10
    assert cache[3] == 30

def test_lfu_getitem_cache_size_boundary():
    """Test __getitem__ behavior when cache is exactly at maxsize."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    _ = cache[1]
    cache[3] = 30
    assert 1 in cache
    assert 3 in cache
    assert 2 not in cache

def test_lfu_getitem_access_order():
    """Test that accessing items changes their frequency."""
    cache = LFUCache(maxsize=3)
    cache[1] = 10
    cache[2] = 20
    cache[3] = 30
    _ = cache[1]
    _ = cache[2]
    _ = cache[3]
    _ = cache[1]
    cache[4] = 40
    assert 4 in cache
    assert 1 in cache
    assert len(cache) == 3
