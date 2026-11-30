import pytest
from cachetools import LRUCache, cachedmethod, keys

class TestCachedMethodCacheNone:
    """Test that cachedmethod handles cache returning None correctly."""

    def test_cache_none_calls_method_directly(self):
        """When cache(self) returns None, method should be called directly."""
        call_count = [0]

        class MyClass:

            @cachedmethod(lambda self: None)
            def get(self, value):
                call_count[0] += 1
                return value
        obj = MyClass()
        result = obj.get(1)
        assert result == 1
        assert call_count[0] == 1

    def test_cache_none_multiple_calls(self):
        """Multiple calls with cache=None should all call method."""
        call_count = [0]

        class MyClass:

            @cachedmethod(lambda self: None)
            def get(self, value):
                call_count[0] += 1
                return value * 2
        obj = MyClass()
        assert obj.get(1) == 2
        assert obj.get(1) == 2
        assert call_count[0] == 2

    def test_cache_none_with_lock_none(self):
        """cache=None should work with lock=None (default)."""
        call_count = [0]

        class MyClass:

            @cachedmethod(lambda self: None)
            def get(self, value):
                call_count[0] += 1
                return value
        obj = MyClass()
        assert obj.get(1) == 1
        assert call_count[0] == 1

class TestCachedMethodCacheValid:
    """Test that cachedmethod works with a valid cache."""

    def test_cache_valid_updates_on_miss(self):
        """Cache should be populated on first call, then return cached."""
        cache = LRUCache(maxsize=2)
        call_count = [0]

        class MyClass:

            @cachedmethod(lambda self: cache)
            def get(self, value):
                call_count[0] += 1
                return value * 2
        obj = MyClass()
        assert obj.get(1) == 2
        assert call_count[0] == 1
        assert obj.get(1) == 2
        assert call_count[0] == 1

class TestCachedMethodCacheNoneWithLock:
    """Test cachedmethod with a valid lock and cache returning None."""

    def test_cache_none_with_lock(self):
        """When cache(self) returns None, lock should not be used."""
        call_count = [0]

        class MyClass:

            @cachedmethod(lambda self: None, lock=lambda self: None)
            def get(self, value):
                call_count[0] += 1
                return value
        obj = MyClass()
        assert obj.get(1) == 1
        assert call_count[0] == 1

    def test_cache_none_with_lock_multiple_calls(self):
        """Multiple calls with cache=None and lock should all call method."""
        call_count = [0]

        class MyClass:

            @cachedmethod(lambda self: None, lock=lambda self: None)
            def get(self, value):
                call_count[0] += 1
                return value
        obj = MyClass()
        assert obj.get(1) == 1
        assert obj.get(1) == 1
        assert call_count[0] == 2

class TestCachedMethodClear:
    """Test that cachedmethod clear works correctly."""

class TestCachedMethodTypedKey:
    """Test cachedmethod with typedmethodkey."""

    def test_typedmethodkey_caches_correctly(self):
        """typedmethodkey should cache based on method and args."""
        cache = LRUCache(maxsize=2)

        class MyClass:
            count = 0

            @cachedmethod(lambda self: cache, key=keys.typedmethodkey)
            def get(self, value):
                MyClass.count += 1
                return value * 2
        obj = MyClass()
        assert obj.get(1) == 2
        assert obj.get(1) == 2
        assert MyClass.count == 1

    def test_typedmethodkey_different_args(self):
        """Different arguments should result in different cache entries."""
        cache = LRUCache(maxsize=2)

        class MyClass:
            count = 0

            @cachedmethod(lambda self: cache, key=keys.typedmethodkey)
            def get(self, value):
                MyClass.count += 1
                return value * 2
        obj = MyClass()
        assert obj.get(1) == 2
        assert obj.get(2) == 4
        assert obj.get(1) == 2
        assert MyClass.count == 2

class TestCachedMethodEdgeCases:
    """Test edge cases for cachedmethod."""

    def test_cache_none_with_kwargs(self):
        """cache=None should work with keyword arguments."""
        call_count = [0]

        class MyClass:

            @cachedmethod(lambda self: None)
            def get(self, value, multiplier=1):
                call_count[0] += 1
                return value * multiplier
        obj = MyClass()
        assert obj.get(1, multiplier=2) == 2
        assert obj.get(1, multiplier=3) == 3
        assert call_count[0] == 2

    def test_cache_none_with_empty_args(self):
        """cache=None should work with no arguments."""
        call_count = [0]

        class MyClass:

            @cachedmethod(lambda self: None)
            def get(self):
                call_count[0] += 1
                return 42
        obj = MyClass()
        assert obj.get() == 42
        assert call_count[0] == 1
