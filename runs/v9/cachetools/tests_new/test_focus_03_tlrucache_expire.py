import pytest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing."""

    def __init__(self, initial=0):
        self._time = initial

    def __call__(self):
        return self._time

def test_expire_empty_cache():
    """Test expire() on empty cache."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=timer)
    expired = cache.expire()
    assert expired == []
    assert len(cache) == 0

def test_expire_no_expired_items():
    """Test expire() when no items are expired."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=timer)
    cache[1] = 'a'
    cache[2] = 'b'
    expired = cache.expire(time=0)
    assert expired == []
    assert len(cache) == 2

def test_expire_with_large_order_heap():
    """Test that order heap cleanup works when order is much larger than items."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100, timer=timer)
    for i in range(5):
        cache[i] = str(i)
    timer._time = 100
    cache.expire(time=100)
    for i in range(5, 10):
        cache[i] = str(i)
    timer._time = 200
    expired = cache.expire(time=200)
    assert len(expired) == 5
    assert len(cache) == 5

def test_expire_returns_exact_expired_items():
    """Test that expire() returns exact expired key-value pairs."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=timer)
    cache[1] = 'value1'
    cache[2] = 'value2'
    cache[3] = 'value3'
    timer._time = 100
    expired = cache.expire(time=100)
    assert len(expired) == 3
    values = {v for _, v in expired}
    assert values == {'value1', 'value2', 'value3'}
    keys = [k for k, _ in expired]
    assert set(keys) == {1, 2, 3}
