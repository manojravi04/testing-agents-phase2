import pytest
from cachetools import TLRUCache

class Timer:
    """Timer class for testing, similar to existing tests."""

    def __init__(self, start_time=0):
        self._time = start_time

    def __call__(self):
        return self._time

    def advance(self, delta):
        self._time += delta

def test_item_exactly_at_expiry_is_valid():
    """Test that items exactly at expiry time are still valid.
    
    The expiration check uses <=, so items at exactly the expiry time
    should be considered valid and return their value.
    """
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=Timer())
    cache[1] = 100
    cache.timer.advance(10)
    assert cache[1] == 100

def test_new_item_after_expired_item():
    """Test adding a new item after an item has expired.
    
    When an item expires, it should be removed from the cache
    and a new item can be added in its place.
    """
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=Timer())
    cache[1] = 100
    assert cache[1] == 100
    cache.timer.advance(11)
    with pytest.raises(KeyError):
        cache[1]
    cache[2] = 200
    assert cache[2] == 200
