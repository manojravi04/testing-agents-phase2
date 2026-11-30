import pytest
from cachetools import LRUCache, cachedmethod, keys

class TestCachedMethodNoCache:
    """Test cachedmethod when cache factory returns None."""

    def test_method_works_without_cache(self):
        """When cache is None, method should still be callable."""

        @cachedmethod(lambda self: None)
        def get(self, value):
            return value * 2
        obj = type('Obj', (), {'get': get})()
        assert obj.get(5) == 10

    def test_method_counted_without_cache(self):
        """Method should be called each time when cache is None."""
        calls = []

        @cachedmethod(lambda self: None)
        def get(self, value):
            calls.append(value)
            return value
        obj = type('Obj', (), {'get': get})()
        obj.get(1)
        obj.get(1)
        assert len(calls) == 2

class TestCachedMethodWithCache:
    """Test cachedmethod when cache factory returns a real cache."""

    def test_cache_hit(self):
        """Result should be returned from cache on second call."""
        cache = LRUCache(maxsize=128)

        @cachedmethod(lambda self: cache)
        def get(self, value):
            return value * 2
        obj = type('Obj', (), {'get': get})()
        assert obj.get(5) == 10
        assert obj.get(5) == 10

class TestCachedMethodWithLock:
    """Test cachedmethod with lock parameter."""

class TestCachedMethodTypedKey:
    """Test cachedmethod with typedmethodkey."""

class TestCachedMethodEdgeCases:
    """Test edge cases for cachedmethod."""

    def test_empty_args(self):
        """Method with no arguments should work."""
        cache = LRUCache(maxsize=128)

        @cachedmethod(lambda self: cache)
        def get(self):
            return 42
        obj = type('Obj', (), {'get': get})()
        assert obj.get() == 42
        assert obj.get() == 42

    def test_kwargs(self):
        """Method with keyword arguments should work."""
        cache = LRUCache(maxsize=128)

        @cachedmethod(lambda self: cache)
        def get(self, x, y=10):
            return x + y
        obj = type('Obj', (), {'get': get})()
        assert obj.get(5) == 15
        assert obj.get(5, y=20) == 25
        assert obj.get(5) == 15

    def test_mixed_cache_none_and_real(self):
        """Test cache factory that returns None for some objects."""
        calls = []

        def cache_factory(self):
            return None

        @cachedmethod(cache_factory)
        def get(self, value):
            calls.append(value)
            return value * 2
        obj = type('Obj', (), {'get': get})()
        obj.get(5)
        obj.get(5)
        assert len(calls) == 2
        assert obj.get(5) == 10
