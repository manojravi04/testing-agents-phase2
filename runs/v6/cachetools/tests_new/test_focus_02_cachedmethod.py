import pytest
from cachetools import LRUCache, cachedmethod, keys

class TestCacheReturnsNoneNoLock:
    """Test cachedmethod when cache(self) returns None (line 823)."""

    def test_method_calls_when_cache_is_none(self):
        """When cache returns None, method should be called directly."""
        call_count = 0

        class MyClass:

            @cachedmethod(lambda self: None)
            def get(self, value):
                nonlocal call_count
                call_count += 1
                return value * 2
        obj = MyClass()
        result = obj.get(5)
        assert result == 10
        assert call_count == 1

    def test_method_calls_again_when_cache_is_none(self):
        """When cache returns None, method should be called on each call."""
        call_count = 0

        class MyClass:

            @cachedmethod(lambda self: None)
            def get(self, value):
                nonlocal call_count
                call_count += 1
                return value * 2
        obj = MyClass()
        obj.get(5)
        obj.get(5)
        assert call_count == 2

    def test_method_with_args_when_cache_is_none(self):
        """When cache returns None, method should handle args correctly."""
        call_count = 0

        class MyClass:

            @cachedmethod(lambda self: None)
            def get(self, value):
                nonlocal call_count
                call_count += 1
                return value + 10
        obj = MyClass()
        result = obj.get(20)
        assert result == 30
        assert call_count == 1

class TestCacheReturnsNoneWithLock:
    """Test cachedmethod when cache(self) returns None with lock (line 848)."""

    def test_method_calls_when_cache_is_none_with_lock(self):
        """When cache returns None with lock, method should be called directly."""
        call_count = 0

        class MyClass:

            @cachedmethod(lambda self: None, lock=lambda self: None)
            def get(self, value):
                nonlocal call_count
                call_count += 1
                return value * 2
        obj = MyClass()
        result = obj.get(5)
        assert result == 10
        assert call_count == 1

    def test_method_calls_again_when_cache_is_none_with_lock(self):
        """When cache returns None with lock, method should be called on each call."""
        call_count = 0

        class MyClass:

            @cachedmethod(lambda self: None, lock=lambda self: None)
            def get(self, value):
                nonlocal call_count
                call_count += 1
                return value * 2
        obj = MyClass()
        obj.get(5)
        obj.get(5)
        assert call_count == 2

    def test_method_with_kwargs_when_cache_is_none_with_lock(self):
        """When cache returns None with lock, method should handle kwargs correctly."""
        call_count = 0

        class MyClass:

            @cachedmethod(lambda self: None, lock=lambda self: None)
            def get(self, value, multiplier=1):
                nonlocal call_count
                call_count += 1
                return value * multiplier
        obj = MyClass()
        result = obj.get(5, multiplier=3)
        assert result == 15
        assert call_count == 1

class TestTypedMethodKeyWithCacheNone:
    """Test cachedmethod with typedmethodkey when cache returns None."""

    def test_typedmethodkey_with_none_cache(self):
        """typedmethodkey should work even when cache returns None."""
        call_count = 0

        class MyClass:

            @cachedmethod(lambda self: None, key=keys.typedmethodkey)
            def get(self, value):
                nonlocal call_count
                call_count += 1
                return value * 2
        obj = MyClass()
        result = obj.get(5)
        assert result == 10
        assert call_count == 1

class TestCacheReturnsNoneEdgeCases:
    """Test edge cases when cache returns None."""

    def test_empty_cache_none_returns_method_call(self):
        """Empty cache that returns None should call method."""
        call_count = 0

        class MyClass:

            @cachedmethod(lambda self: None)
            def get(self, value):
                nonlocal call_count
                call_count += 1
                return value
        obj = MyClass()
        assert obj.get(1) == 1
        assert call_count == 1

    def test_none_cache_with_multiple_values(self):
        """None cache should call method for each different value."""
        call_count = 0

        class MyClass:

            @cachedmethod(lambda self: None)
            def get(self, value):
                nonlocal call_count
                call_count += 1
                return value
        obj = MyClass()
        obj.get(1)
        obj.get(2)
        obj.get(3)
        assert call_count == 3

    def test_none_cache_with_same_value(self):
        """None cache should call method even for same value."""
        call_count = 0

        class MyClass:

            @cachedmethod(lambda self: None)
            def get(self, value):
                nonlocal call_count
                call_count += 1
                return value
        obj = MyClass()
        obj.get(1)
        obj.get(1)
        obj.get(1)
        assert call_count == 3

class TestNormalCacheBehavior:
    """Test cachedmethod with normal cache behavior."""

    def test_cache_miss(self):
        """Cached method should call method and store result on miss."""
        call_count = 0

        class MyClass:

            @cachedmethod(lambda self: LRUCache(maxsize=100))
            def get(self, value):
                nonlocal call_count
                call_count += 1
                return value * 2
        obj = MyClass()
        assert obj.get(5) == 10
        assert call_count == 1
        assert obj.get(6) == 12
        assert call_count == 2

    def test_cache_clear(self):
        """Clearing cache should make subsequent calls miss."""
        call_count = 0

        class MyClass:

            def __init__(self):
                self.cache = LRUCache(maxsize=100)

            @cachedmethod(lambda self: self.cache)
            def get(self, value):
                nonlocal call_count
                call_count += 1
                return value * 2

            def clear(self):
                self.cache.clear()
        obj = MyClass()
        assert obj.get(5) == 10
        assert call_count == 1
        obj.clear()
        assert obj.get(5) == 10
        assert call_count == 2
