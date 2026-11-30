import math
import pytest
from cachetools import TTLCache

class FakeTimer:
    """Fake timer that returns a fixed time value."""

    def __init__(self, start_time=0.0):
        self._time = start_time

    def __call__(self):
        return self._time

    def __enter__(self):
        return self._time

    def __exit__(self, *args):
        pass

class TestTTLCacheIter:
    """Tests for TTLCache.__iter__ focusing on edge cases and expiration."""

    def test_iter_empty_cache(self):
        """Iterator returns nothing for empty cache."""
        cache = TTLCache(maxsize=3, ttl=10, timer=FakeTimer(0))
        result = list(cache)
        assert result == []

    def test_iter_all_valid(self):
        """Iterator returns all valid keys when nothing expired."""
        cache = TTLCache(maxsize=3, ttl=10, timer=FakeTimer(0))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        result = list(cache)
        assert result == [1, 2, 3]

    def test_iter_partial_expired(self):
        """Iterator returns only non-expired keys."""
        cache = TTLCache(maxsize=5, ttl=2, timer=FakeTimer(0))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        cache[4] = 4
        cache[5] = 5
        with cache.timer as time:
            time = 1.5
        result = list(cache)
        assert result == [1, 2, 3, 4, 5]

    def test_iter_at_exact_expiry(self):
        """Iterator behavior at exact expiry time."""
        cache = TTLCache(maxsize=3, ttl=2, timer=FakeTimer(0))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        with cache.timer as time:
            time = 2.0
        result = list(cache)
        assert result == [1, 2, 3]

    def test_iter_mixed_expiry_times(self):
        """Iterator handles items with different insertion times."""
        cache = TTLCache(maxsize=5, ttl=2, timer=FakeTimer(0))
        cache[1] = 1
        cache[2] = 2
        with cache.timer as time:
            time = 1.0
        cache[3] = 3
        cache[4] = 4
        with cache.timer as time:
            time = 1.5
        result = list(cache)
        assert result == [1, 2, 3, 4]

    def test_iter_after_new_insertion(self):
        """Iterator includes newly inserted items."""
        cache = TTLCache(maxsize=5, ttl=2, timer=FakeTimer(0))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        with cache.timer as time:
            time = 1.0
        cache[4] = 4
        cache[5] = 5
        result = list(cache)
        assert result == [1, 2, 3, 4, 5]
