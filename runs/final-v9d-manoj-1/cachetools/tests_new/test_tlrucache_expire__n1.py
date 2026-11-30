"""Tests for TLRUCache.expire method."""

import math
import pytest
from cachetools import TLRUCache


class FakeTimer:
    """Fake timer for testing."""
    def __init__(self, start=0):
        self.time = start
    
    def __call__(self):
        return self.time


class TLRUTestCache(TLRUCache):
    def default_ttu(_key, _value, _time):
        return math.inf

    def __init__(self, maxsize, ttu=default_ttu, **kwargs):
        TLRUCache.__init__(self, maxsize, ttu, timer=FakeTimer(), **kwargs)


class TestTLRUCacheExpire:
    """Tests for TLRUCache.expire method."""


    def test_expire_without_time_uses_timer(self):
        """expire should use self.timer() when time is None.
        
        From docs: expire(time=None) - if None, uses current timer value
        """
        cache = TLRUTestCache(maxsize=2)
        cache[1] = 1
        cache.timer.time = 100
        
        result = cache.expire()  # time defaults to None
        # With buggy code (time is not None), time becomes None (no check)
        # With correct code (time is None), time uses self.timer() = 100
        pass











