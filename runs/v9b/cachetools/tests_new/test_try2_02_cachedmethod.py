import pytest
from cachetools import LRUCache, cachedmethod, keys

class TestCachedMethodWithValidCache:
    """Test cachedmethod with a valid cache implementation"""

    def test_cache_stores_and_retrieves(self):
        """Cache should store first call result and return it on second call."""
        cache = LRUCache(maxsize=10)
        call_count = [0]

        @cachedmethod(lambda self: cache)
        def get(self, value):
            call_count[0] += 1
            return value * 2
        obj = object()
        result1 = get(obj, 5)
        result2 = get(obj, 5)
        assert result1 == 10
        assert result2 == 10
        assert call_count[0] == 1

class TestCachedMethodWithDifferentArguments:
    """Test cachedmethod with multiple different argument combinations"""

    def test_different_arguments_cached_separately(self):
        """Different argument combinations should be cached separately."""
        cache = LRUCache(maxsize=10)
        call_count = [0]

        @cachedmethod(lambda self: cache)
        def get(self, value, multiplier):
            call_count[0] += 1
            return value * multiplier
        obj = object()
        get(obj, 2, 3)
        get(obj, 2, 3)
        get(obj, 2, 4)
        get(obj, 3, 3)
        assert call_count[0] == 3

class TestCachedMethodCacheCapacity:
    """Test cachedmethod with cache capacity limits"""

class TestCachedMethodWithTypedMethodKey:
    """Test cachedmethod with typedmethodkey for type safety"""

class TestCachedMethodLockBehavior:
    """Test cachedmethod with lock for thread safety"""

class TestCachedMethodReturnValues:
    """Test cachedmethod returns correct values in various scenarios"""

    def test_none_cache_returns_method_result_not_none(self):
        """When cache is None, should return method result, not None."""

        @cachedmethod(lambda self: None)
        def get(self, value):
            return value + 100
        obj = object()
        result = get(obj, 5)
        assert result == 105

    def test_valid_cache_returns_cached_value(self):
        """With valid cache, should return cached value."""
        cache = LRUCache(maxsize=10)

        @cachedmethod(lambda self: cache)
        def get(self, value):
            return value * 10
        obj = object()
        result = get(obj, 7)
        assert result == 70
        result2 = get(obj, 7)
        assert result2 == 70

class TestCachedMethodStateAfterOperations:
    """Test state of cache after various operations"""
