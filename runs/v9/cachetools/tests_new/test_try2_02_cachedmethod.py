import pytest
from cachetools import LRUCache, cachedmethod, keys

def test_cache_none_with_lock_not_used():
    """Test that lock is not used when cache returns None."""
    call_count = [0]
    lock_used = [0]

    def cache_func(self):
        return None

    def lock_func(self):
        lock_used[0] += 1
        return None

    class TestClass:

        @cachedmethod(cache_func, lock=lock_func)
        def get(self, value):
            call_count[0] += 1
            return value * 2
    obj = TestClass()
    obj.get(5)
    obj.get(5)
    obj.get(10)
    assert call_count[0] == 3
    assert lock_used[0] == 0

def test_cache_with_empty_cache():
    """Test behavior with empty cache initially."""
    call_count = [0]

    def cache_func(self):
        return LRUCache(maxsize=128)

    class TestClass:

        @cachedmethod(cache_func)
        def get(self, value):
            call_count[0] += 1
            return value * 2
    obj = TestClass()
    result = obj.get(5)
    assert result == 10
    assert call_count[0] == 1

def test_cache_none_with_typedmethodkey():
    """Test typedmethodkey when cache returns None."""
    call_count = [0]

    def cache_func(self):
        return None

    class TestClass:

        @cachedmethod(cache_func, key=keys.typedmethodkey)
        def get(self, value):
            call_count[0] += 1
            return value * 2
    obj = TestClass()
    obj.get(5)
    obj.get(5)
    obj.get(10)
    assert call_count[0] == 3

def test_cache_with_small_maxsize():
    """Test cache eviction with very small maxsize."""
    call_count = [0]

    def cache_func(self):
        return LRUCache(maxsize=1)

    class TestClass:

        @cachedmethod(cache_func)
        def get(self, value):
            call_count[0] += 1
            return value * 2
    obj = TestClass()
    obj.get(1)
    obj.get(2)
    obj.get(1)
    assert call_count[0] == 3
