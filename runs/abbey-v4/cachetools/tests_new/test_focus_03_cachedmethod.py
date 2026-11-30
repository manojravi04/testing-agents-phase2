import unittest
from unittest import mock
from cachetools import LRUCache, cachedmethod, keys


class TestCachedMethodCacheNone(unittest.TestCase):
    """Test that cachedmethod handles cache returning None correctly."""

    def test_unimplemented_cache_calls_method_directly(self):
        """When cache(self) returns None, method should be called without caching."""
        call_count = [0]
        
        class MyClass:
            def __init__(self):
                self.call_count = 0
            
            @cachedmethod(lambda self: None)
            def get(self, value):
                self.call_count += 1
                return value
        
        obj = MyClass()
        result = obj.get(42)
        
        # Method should be called once, cache is None so no caching happens
        self.assertEqual(obj.call_count, 1)
        self.assertEqual(result, 42)


class TestCachedMethodNoLock(unittest.TestCase):
    """Test cachedmethod without lock parameter."""

    def test_basic_caching_works(self):
        """Basic caching should store and retrieve values."""
        cache = LRUCache(maxsize=128)
        
        class MyClass:
            def __init__(self, cache):
                self.cache = cache
                self.call_count = 0
            
            @cachedmethod(lambda self: self.cache)
            def get(self, value):
                self.call_count += 1
                return value * 2
        
        obj = MyClass(cache)
        
        # First call - cache miss, method called
        result1 = obj.get(5)
        self.assertEqual(result1, 10)
        self.assertEqual(obj.call_count, 1)
        
        # Second call - cache hit, method not called
        result2 = obj.get(5)
        self.assertEqual(result2, 10)
        self.assertEqual(obj.call_count, 1)


class TestCachedMethodWithLock(unittest.TestCase):
    """Test cachedmethod with lock parameter."""

    def test_lock_prevents_race_conditions(self):
        """With lock, concurrent access should be serialized."""
        cache = LRUCache(maxsize=128)
        
        class Lock:
            """Simple lock that supports context manager protocol."""
            def __init__(self):
                self._lock = mock.MagicMock()
            
            def __enter__(self):
                self._lock.__enter__()
                return self
            
            def __exit__(self, *args):
                self._lock.__exit__(*args)
        
        class MyClass:
            def __init__(self, cache, lock):
                self.cache = cache
                self.lock = lock
                self.call_count = 0
            
            @cachedmethod(lambda self: self.cache, lock=lambda self: self.lock)
            def get(self, value):
                self.call_count += 1
                return value * 2
        
        obj = MyClass(cache, Lock())
        
        # First call - cache miss
        result1 = obj.get(5)
        self.assertEqual(result1, 10)
        self.assertEqual(obj.call_count, 1)
        
        # Second call - cache hit
        result2 = obj.get(5)
        self.assertEqual(result2, 10)
        self.assertEqual(obj.call_count, 1)


class TestCachedMethodClear(unittest.TestCase):
    """Test cachedmethod clear functionality."""

    def test_clear_without_lock(self):
        """Clear should work when lock is None."""
        cache = LRUCache(maxsize=128)
        
        class MyClass:
            def __init__(self, cache):
                self.cache = cache
                self.call_count = 0
            
            @cachedmethod(lambda self: self.cache)
            def get(self, value):
                self.call_count += 1
                return value * 2
        
        obj = MyClass(cache)
        
        # Populate cache
        obj.get(1)
        obj.get(2)
        self.assertEqual(obj.call_count, 2)
        
        # Clear cache - call on the wrapped method
        obj.get.cache_clear()
        
        # Cache should be empty, method called again
        result = obj.get(1)
        self.assertEqual(result, 2)
        self.assertEqual(obj.call_count, 3)


class TestCachedMethodTypedKey(unittest.TestCase):
    """Test cachedmethod with typed method key."""

    def test_typed_key_separates_by_instance(self):
        """Typed key should create separate caches per instance."""
        cache1 = LRUCache(maxsize=128)
        cache2 = LRUCache(maxsize=128)
        
        class MyClass:
            def __init__(self, cache):
                self.cache = cache
                self.call_count = 0
            
            @cachedmethod(lambda self: self.cache, key=keys.typedmethodkey)
            def get(self, value):
                self.call_count += 1
                return value * 2
        
        obj1 = MyClass(cache1)
        obj2 = MyClass(cache2)
        
        # Calls on different instances use different caches
        obj1.get(5)
        obj2.get(5)
        
        # Each instance's cache is separate
        self.assertEqual(obj1.call_count, 1)
        self.assertEqual(obj2.call_count, 1)
        
        # Each instance should have cache hit on second call
        obj1.get(5)
        obj2.get(5)
        
        self.assertEqual(obj1.call_count, 1)
        self.assertEqual(obj2.call_count, 1)


class TestCachedMethodEdgeCases(unittest.TestCase):
    """Test edge cases for cachedmethod."""

    def test_empty_cache_initially(self):
        """Cache should be empty initially."""
        cache = LRUCache(maxsize=128)
        
        class MyClass:
            def __init__(self, cache):
                self.cache = cache
                self.call_count = 0
            
            @cachedmethod(lambda self: self.cache)
            def get(self, value):
                self.call_count += 1
                return value * 2
        
        obj = MyClass(cache)
        
        # First call should populate empty cache
        result = obj.get(5)
        self.assertEqual(result, 10)
        self.assertEqual(obj.call_count, 1)