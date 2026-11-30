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

class TestTTLCacheIterEdgeCases:
    """Tests for TTLCache.__iter__ focusing on boundary conditions and edge cases."""

    def test_iter_with_maxsize_one(self):
        """Iterator works with cache of maxsize 1."""
        cache = TTLCache(maxsize=1, ttl=10, timer=FakeTimer(0))
        cache[1] = 1
        result = list(cache)
        assert result == [1]

    def test_iter_with_maxsize_zero(self):
        """Iterator returns empty list for cache with maxsize 0."""
        cache = TTLCache(maxsize=0, ttl=10, timer=FakeTimer(0))
        result = list(cache)
        assert result == []

    def test_iter_just_before_expiry(self):
        """Iterator includes items when time is just before expiry."""
        cache = TTLCache(maxsize=3, ttl=5, timer=FakeTimer(0))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        with cache.timer as time:
            time = 4.999
        result = list(cache)
        assert result == [1, 2, 3]

    def test_iter_with_different_ttl_values(self):
        """Iterator handles items with different TTL values correctly."""
        cache = TTLCache(maxsize=10, ttl=100, timer=FakeTimer(0))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        with cache.timer as time:
            time = 50.0
        result = list(cache)
        assert result == [1, 2, 3]

    def test_iter_after_deletion(self):
        """Iterator works correctly after items have been deleted."""
        cache = TTLCache(maxsize=5, ttl=10, timer=FakeTimer(0))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        del cache[2]
        result = list(cache)
        assert result == [1, 3]

    def test_iter_with_large_ttl(self):
        """Iterator works with very large TTL values."""
        cache = TTLCache(maxsize=3, ttl=1000000, timer=FakeTimer(0))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        result = list(cache)
        assert result == [1, 2, 3]

    def test_iter_with_small_ttl(self):
        """Iterator works with very small TTL values."""
        cache = TTLCache(maxsize=3, ttl=0.001, timer=FakeTimer(0))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        with cache.timer as time:
            time = 0.0005
        result = list(cache)
        assert result == [1, 2, 3]

    def test_iter_multiple_operations(self):
        """Iterator works after multiple add operations."""
        cache = TTLCache(maxsize=5, ttl=10, timer=FakeTimer(0))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        cache[4] = 4
        cache[5] = 5
        result = list(cache)
        assert result == [1, 2, 3, 4, 5]

    def test_iter_with_infinite_ttl(self):
        """Iterator works with infinite TTL (math.inf)."""
        cache = TTLCache(maxsize=3, ttl=math.inf, timer=FakeTimer(0))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        result = list(cache)
        assert result == [1, 2, 3]
