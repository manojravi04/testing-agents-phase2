"""
Test plan:
line 538: TLRUCache.__contains__ uses < instead of <= for expiration check
  Bug: item appears valid when timer() == expires, but should be expired
line 408: TTLCache.__contains__ uses < instead of <= for expiration check  
  Bug: item appears valid when timer() == expires, but should be expired
"""

import math
import pytest
from cachetools import TLRUCache, TTLCache


class Timer:
    """Fake timer for testing."""
    def __init__(self, auto=False):
        self.auto = auto
        self.time = 0

    def __call__(self):
        if self.auto:
            self.time += 1
        return self.time

    def tick(self):
        self.time += 1


class TLRUTestCache(TLRUCache):
    """TLRUCache with controllable timer."""
    def default_ttu(_key, _value, _time):
        return math.inf

    def __init__(self, maxsize, ttu=default_ttu, **kwargs):
        TLRUCache.__init__(self, maxsize, ttu, timer=Timer(), **kwargs)


class TestTLRUCacheContains:
    """Test TLRUCache.__contains__ at expiration boundary."""




    def test_key_not_in_cache_when_expired(self):
        """Key should not be in cache when expired."""
        cache = TLRUTestCache(maxsize=2, ttu=lambda k, v, t: t + 1)
        cache[1] = 1
        assert 1 in cache
        cache.timer.tick()  # time = 1, expires at 1 - should be expired
        assert 1 not in cache
        with pytest.raises(KeyError):
            cache[1]







class TestTTLCacheContains:
    """Test TTLCache.__contains__ at expiration boundary."""




    def test_key_not_in_cache_when_expired(self):
        """Key should not be in cache when expired."""
        cache = TTLCache(maxsize=2, ttl=1, timer=Timer())
        cache[1] = 1
        assert 1 in cache
        cache.timer.tick()  # time = 1, expires at 1 - should be expired
        assert 1 not in cache
        with pytest.raises(KeyError):
            cache[1]





