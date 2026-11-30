"""Tests for TLRUCache.__getitem__ and TTLCache.__getitem__."""

import pytest
from cachetools import TLRUCache, TTLCache


class FakeClock:
    """Fake clock for testing expiration boundaries."""
    def __init__(self, start=0):
        self.time = start
    
    def tick(self):
        self.time += 1
    
    def __call__(self):
        return self.time


def test_tlrucache_expired_at_exact_time():
    """When timer equals expires, item should be expired.
    
    Note: The documentation states items expire when they've exceeded their
    time-to-use. At the exact expiration time (timer == expires), the item
    should be expired (not accessible). This tests the boundary condition.
    """
    clock = FakeClock(start=0)
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 1, timer=clock)
    cache[1] = 1
    clock.tick()  # timer=1, expires=1
    # timer == expires, item should be expired (raise KeyError)
    with pytest.raises(KeyError):
        cache[1]




def test_ttlcache_expired_at_exact_time():
    """When timer equals expires, item should be expired.
    
    Note: Similar to TLRUCache, TTLCache items should be expired at the
    exact expiration time (timer == expires), as they've exceeded their
    time-to-live.
    """
    clock = FakeClock(start=0)
    cache = TTLCache(maxsize=2, ttl=1, timer=clock)
    cache[1] = 1
    clock.tick()  # timer=1, expires=1
    # timer == expires, item should be expired (raise KeyError)
    with pytest.raises(KeyError):
        cache[1]












