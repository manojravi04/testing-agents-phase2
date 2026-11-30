import math
import pytest
from cachetools import TTLCache

class Timer:
    """Fake timer for testing."""

    def __init__(self, start=0):
        self._time = start

    def __call__(self):
        return self._time

class TestTTLCacheDelitem:
    """Tests for TTLCache.__delitem__ method."""

    def test_delitem_cache_size_one(self):
        """Deleting the only item in a size-1 cache."""
        cache = TTLCache(maxsize=1, ttl=5, timer=Timer())
        cache[1] = 100
        del cache[1]
        assert 1 not in cache
        assert len(cache) == 0

    def test_delitem_cache_size_zero(self):
        """Deleting from empty cache raises KeyError."""
        cache = TTLCache(maxsize=10, ttl=5, timer=Timer())
        with pytest.raises(KeyError):
            del cache[1]
        assert len(cache) == 0

    def test_delitem_very_large_ttl(self):
        """Item with very large TTL never expires."""
        cache = TTLCache(maxsize=10, ttl=math.inf, timer=Timer())
        cache[1] = 100
        cache._time = 1000000000
        del cache[1]
        assert 1 not in cache
        assert len(cache) == 0

    def test_delitem_timer_exactly_at_expiry_multiple(self):
        """Multiple items, timer exactly at expiry for some."""
        cache = TTLCache(maxsize=10, ttl=5, timer=Timer())
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        cache._time = 5
        del cache[1]
        assert 1 not in cache
        assert 2 in cache
        assert 3 in cache
        assert len(cache) == 2

    def test_delitem_just_before_expiry_multiple(self):
        """Multiple items, timer just before expiry."""
        cache = TTLCache(maxsize=10, ttl=5, timer=Timer())
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        cache._time = 4.999999
        del cache[1]
        assert 1 not in cache
        assert 2 in cache
        assert 3 in cache
        assert len(cache) == 2

    def test_delitem_key_added_after_expiry(self):
        """Add item after expiry time, should be deletable."""
        cache = TTLCache(maxsize=10, ttl=5, timer=Timer())
        cache[1] = 1
        cache._time = 10
        cache[2] = 2
        del cache[2]
        assert 2 not in cache
        assert 1 in cache
        assert len(cache) == 1
