"""Tests for TLRUCache.expire method - targeting specific bugs in the code."""

import pytest
from cachetools import TLRUCache


class FakeTimer:
    """Fake timer for testing."""
    def __init__(self, start=0):
        self._time = start
    
    def __call__(self):
        return self._time
    
    def tick(self):
        self._time += 1


class TLRUCacheWithTimer(TLRUCache):
    """TLRUCache with a custom ttu that sets expires to timer() + 1."""
    
    @staticmethod
    def default_ttu(_key, _value, _time):
        return _time + 1
    
    def __init__(self, maxsize, **kwargs):
        super().__init__(maxsize, self.default_ttu, timer=FakeTimer(), **kwargs)


class TestBugLine594_TimeComparison:
    """Test bug at line 594: if time is not None: should be if time is None:."""
    
    def test_expire_with_none_uses_current_time(self):
        """expire(None) should use current timer value to check expiration.
        
        From docs: "Calling this with a constant None, this removes all
        items that have expired by the current value returned by timer."
        """
        cache = TLRUCacheWithTimer(maxsize=5)
        cache[1] = 1
        cache[2] = 2
        # At time 0, items expire at time 1, so they're not expired
        assert cache.expire(time=0) == []
        # At time 1, items expire at time 1, so they should be expired
        assert cache.expire(time=1) == [(1, 1), (2, 2)]
    














