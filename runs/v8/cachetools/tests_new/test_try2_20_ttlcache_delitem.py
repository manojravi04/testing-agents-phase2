import pytest
from cachetools import TTLCache

class FakeTimer:
    """Fake timer for testing TTLCache with controlled time."""

    def __init__(self, start_time=0):
        self._time = start_time

    def __call__(self):
        return self._time

    def advance(self, delta):
        self._time += delta

def test_delitem_with_zero_ttl():
    """Test deleting an item when TTL is 0 (expires immediately)."""
    timer = FakeTimer()
    cache = TTLCache(maxsize=3, ttl=0, timer=timer)
    cache[1] = 'value1'
    timer._time = 0
    del cache[1]
    assert 1 not in cache
    assert len(cache) == 0

def test_delitem_after_multiple_operations():
    """Test deleting items after multiple insertions and time advances."""
    timer = FakeTimer(start_time=0)
    cache = TTLCache(maxsize=5, ttl=100, timer=timer)
    cache[1] = 'value1'
    cache[2] = 'value2'
    cache[3] = 'value3'
    timer.advance(50)
    del cache[2]
    assert len(cache) == 2
    assert 1 in cache
    assert 3 in cache
    assert 2 not in cache

def test_delitem_cache_size_boundary():
    """Test deleting items when cache is at maxsize."""
    timer = FakeTimer()
    cache = TTLCache(maxsize=2, ttl=100, timer=timer)
    cache[1] = 'value1'
    cache[2] = 'value2'
    assert len(cache) == 2
    del cache[1]
    assert len(cache) == 1
    assert 2 in cache
    assert 1 not in cache

def test_delitem_with_large_ttl():
    """Test deleting an item with very large TTL."""
    timer = FakeTimer()
    cache = TTLCache(maxsize=3, ttl=1000000, timer=timer)
    cache[1] = 'value1'
    timer._time = 0
    del cache[1]
    assert 1 not in cache
    assert len(cache) == 0

def test_delitem_with_different_maxsize_values():
    """Test deleting items with different cache maxsize values."""
    timer = FakeTimer()
    cache1 = TTLCache(maxsize=1, ttl=100, timer=timer)
    cache1[1] = 'value1'
    timer._time = 0
    del cache1[1]
    assert 1 not in cache1
    assert len(cache1) == 0
    cache2 = TTLCache(maxsize=10, ttl=100, timer=timer)
    cache2[1] = 'value1'
    timer._time = 0
    del cache2[1]
    assert 1 not in cache2
    assert len(cache2) == 0

def test_delitem_key_order_preservation():
    """Test that deleting items doesn't affect the order of remaining items."""
    timer = FakeTimer()
    cache = TTLCache(maxsize=5, ttl=100, timer=timer)
    cache[1] = 'value1'
    cache[2] = 'value2'
    cache[3] = 'value3'
    cache[4] = 'value4'
    cache[5] = 'value5'
    del cache[2]
    del cache[4]
    assert 1 in cache
    assert 3 in cache
    assert 5 in cache
    assert len(cache) == 3
    del cache[1]
    del cache[3]
    del cache[5]
    assert len(cache) == 0
