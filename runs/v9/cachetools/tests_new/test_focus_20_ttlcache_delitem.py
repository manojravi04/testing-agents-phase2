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

    def test_delitem_non_expired(self):
        """Deleting a non-expired item should succeed."""
        cache = TTLCache(maxsize=10, ttl=5, timer=Timer())
        cache[1] = 100
        del cache[1]
        assert 1 not in cache
        assert len(cache) == 0

    def test_delitem_at_exact_expiry(self):
        """Deleting at exactly the expiry time should succeed (boundary test)."""
        cache = TTLCache(maxsize=10, ttl=5, timer=Timer())
        cache[1] = 100
        cache._time = 5
        del cache[1]
        assert 1 not in cache
        assert len(cache) == 0

    def test_delitem_just_before_expiry(self):
        """Deleting just before expiry should succeed."""
        cache = TTLCache(maxsize=10, ttl=5, timer=Timer())
        cache[1] = 100
        cache._time = 4.999
        del cache[1]
        assert 1 not in cache
        assert len(cache) == 0

    def test_delitem_multiple_items(self):
        """Deleting multiple items should work correctly."""
        cache = TTLCache(maxsize=10, ttl=5, timer=Timer())
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        cache._time = 0
        del cache[1]
        del cache[2]
        assert 3 in cache
        assert len(cache) == 1
        assert cache[3] == 3

    def test_delitem_with_infinite_ttl(self):
        """Items with infinite TTL should never expire."""
        cache = TTLCache(maxsize=10, ttl=math.inf, timer=Timer())
        cache[1] = 100
        cache._time = 1000000
        del cache[1]
        assert 1 not in cache
        assert len(cache) == 0

    def test_delitem_key_not_in_cache(self):
        """Deleting a key that was never added should raise KeyError."""
        cache = TTLCache(maxsize=10, ttl=5, timer=Timer())
        with pytest.raises(KeyError):
            del cache[999]
        assert len(cache) == 0
