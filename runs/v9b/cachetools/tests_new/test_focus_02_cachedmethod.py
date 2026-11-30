import pytest
from cachetools import LRUCache, cachedmethod, keys

class TestCachedMethodNoneCacheWithoutLock:
    """Test cachedmethod when cache function returns None (line 823)"""

    def test_none_cache_returns_method_result(self):
        """When cache returns None, should return the method's result, not None."""

        @cachedmethod(lambda self: None)
        def get(self, value):
            return value * 2
        obj = object()
        result = get(obj, 5)
        assert result == 10

class TestCachedMethodNoneCacheWithLock:
    """Test cachedmethod when cache function returns None with lock (line 848)"""

    def test_none_cache_with_lock_returns_method_result(self):
        """When cache returns None with lock, should return the method's result."""

        @cachedmethod(lambda self: None, lock=lambda self: None)
        def get(self, value):
            return value * 2
        obj = object()
        result = get(obj, 5)
        assert result == 10

class TestCachedMethodValidCache:
    """Test cachedmethod when cache function returns a valid cache"""

    def test_cache_hit_returns_cached_value(self):
        """When cache has the value, should return from cache without calling method."""
        cache = LRUCache(maxsize=10)
        call_count = [0]

        @cachedmethod(lambda self: cache)
        def get(self, value):
            call_count[0] += 1
            return value * 2
        obj = object()
        result1 = get(obj, 3)
        assert result1 == 6
        assert call_count[0] == 1
        result2 = get(obj, 3)
        assert result2 == 6
        assert call_count[0] == 1

class TestCachedMethodTypedKey:
    """Test cachedmethod with typed method key"""

    def test_typedmethodkey_cache_hit(self):
        """Typed method key should work correctly with cache."""
        cache = LRUCache(maxsize=10)

        @cachedmethod(lambda self: cache, key=keys.typedmethodkey)
        def get(self, value):
            return value * 2
        obj = object()
        result = get(obj, 3)
        assert result == 6
        result2 = get(obj, 3)
        assert result2 == 6

class TestCachedMethodStateAfterOperations:
    """Test the state of cachedmethod after various operations"""
