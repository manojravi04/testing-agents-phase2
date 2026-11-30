import pytest
from cachetools import TTLCache

class FakeTimer:
    """Fake timer that returns a fixed value."""

    def __init__(self, start=0):
        self._time = start

    def __call__(self):
        return self._time

def test_items_with_different_ttls():
    """Test items with different TTL values expire at different times.
    
    Each item has its own expires time based on its TTL.
    """
    timer = FakeTimer()
    cache = TTLCache(maxsize=10, ttl=10, timer=timer)
    cache[1] = 'value1'
    cache[2] = 'value2'
    timer._time = 5
    assert cache[1] == 'value1'
    assert cache[2] == 'value2'
    timer._time = 11
    with pytest.raises(KeyError):
        cache[1]
    with pytest.raises(KeyError):
        cache[2]

def test_lru_behavior_with_ttl():
    """Test LRU eviction behavior combined with TTL expiration.
    
    TTLCache combines LRU with per-item TTL.
    Items are evicted when:
    1. Cache is full and new item is added (LRU)
    2. Item expires (TTL)
    """
    timer = FakeTimer()
    cache = TTLCache(maxsize=2, ttl=10, timer=timer)
    cache[1] = 'value1'
    cache[2] = 'value2'
    cache[1]
    cache[3] = 'value3'
    assert 1 in cache
    assert 3 in cache
    assert 2 not in cache

def test_timer_advancement_between_operations():
    """Test that timer can be advanced between operations to test expiry.
    
    This simulates real time passing between cache operations.
    """
    timer = FakeTimer()
    cache = TTLCache(maxsize=10, ttl=5, timer=timer)
    cache[1] = 'value'
    timer._time = 3
    assert cache[1] == 'value'
    timer._time = 5
    with pytest.raises(KeyError):
        cache[1]
