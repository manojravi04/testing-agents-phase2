import pytest
from cachetools import LRUCache, cachedmethod, keys

class SimpleLock:
    """A simple lock that acts as a context manager."""

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

class TestCachedMethodLockNoneBranch:
    """Test the lock=None branch of cachedmethod."""

    def test_cache_none_lock_none(self):
        """When lock=None and cache returns None, method should be called directly."""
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

    def test_cache_valid_lock_none(self):
        """When lock=None and cache returns a valid cache, results should be cached."""
        cache = LRUCache(maxsize=2)

        class MyClass:

            @cachedmethod(lambda self: cache)
            def get(self, value):
                return value * 2
        obj = MyClass()
        assert obj.get(1) == 2
        assert obj.get(1) == 2
        assert len(cache) == 1

class TestCachedMethodLockProvidedBranch:
    """Test the lock is provided branch of cachedmethod."""

    def test_cache_none_lock_provided(self):
        """When lock is provided and cache returns None, method should be called directly."""
        call_count = [0]

        class MyClass:

            @cachedmethod(lambda self: None, lock=lambda self: SimpleLock())
            def get(self, value):
                call_count[0] += 1
                return value
        obj = MyClass()
        result = obj.get(1)
        assert result == 1
        assert call_count[0] == 1

    def test_cache_valid_lock_provided(self):
        """When lock is provided and cache returns a valid cache, results should be cached."""
        cache = LRUCache(maxsize=2)

        class MyClass:

            @cachedmethod(lambda self: cache, lock=lambda self: SimpleLock())
            def get(self, value):
                return value * 2
        obj = MyClass()
        assert obj.get(1) == 2
        assert obj.get(1) == 2
        assert len(cache) == 1

class TestCachedMethodWithTypedKey:
    """Test cachedmethod with typedmethodkey."""

    def test_typedmethodkey_cache_none(self):
        """typedmethodkey with cache=None should call method directly."""
        call_count = [0]

        class MyClass:

            @cachedmethod(lambda self: None, key=keys.typedmethodkey)
            def get(self, value):
                call_count[0] += 1
                return value
        obj = MyClass()
        result = obj.get(1)
        assert result == 1
        assert call_count[0] == 1

    def test_typedmethodkey_cache_valid(self):
        """typedmethodkey with valid cache should cache results."""
        cache = LRUCache(maxsize=2)

        class MyClass:

            @cachedmethod(lambda self: cache, key=keys.typedmethodkey)
            def get(self, value):
                return value * 2
        obj = MyClass()
        assert obj.get(1) == 2
        assert obj.get(1) == 2
        assert len(cache) == 1
