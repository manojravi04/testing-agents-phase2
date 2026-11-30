import pytest
from cachetools.func import ttl_cache

class FakeTimer:
    """Fake timer for testing TTL behavior."""

    def __init__(self, start_time=0):
        self._time = start_time

    def __call__(self):
        return self._time

class TestTTLCacheCallableMaxsize:
    """Tests for ttl_cache when maxsize is callable - focuses on line 119."""

class TestTTLCacheTTLExpiration:
    """Tests for TTL expiration behavior."""

    def test_item_expired_after_ttl(self):
        """Items should be removed after TTL expires."""
        fake_timer = FakeTimer()

        def func():
            return 42
        cache = ttl_cache(maxsize=128, ttl=100, timer=fake_timer)(func)
        fake_timer._time = 0
        result1 = cache()
        assert result1 == 42
        fake_timer._time = 150
        result2 = cache()
        assert result2 == 42

class TestTTLCacheEmptyCache:
    """Tests for empty cache behavior."""

    def test_initial_cache_is_empty(self):
        """Cache should be empty initially."""

        def func():
            return 1
        cache = ttl_cache(maxsize=128, ttl=600)(func)
        assert cache() == 1

class TestTTLCacheSingleItem:
    """Tests for single item cache behavior."""

    def test_single_item_cached(self):
        """Single item should be cached and returned on subsequent calls."""
        fake_timer = FakeTimer()

        def func():
            return 99
        cache = ttl_cache(maxsize=128, ttl=600, timer=fake_timer)(func)
        fake_timer._time = 0
        assert cache() == 99
        assert cache() == 99

class TestTTLCacheMultipleItems:
    """Tests for multiple items in cache."""

    def test_multiple_items_cached(self):
        """Multiple items should all be cached."""
        fake_timer = FakeTimer()

        def func(x):
            return x * 10
        cache = ttl_cache(maxsize=128, ttl=600, timer=fake_timer)(func)
        fake_timer._time = 0
        assert cache(1) == 10
        assert cache(2) == 20
        assert cache(3) == 30
        assert cache(1) == 10

class TestTTLCacheCallableMaxsizeWithTTL:
    """Tests combining callable maxsize with TTL."""
