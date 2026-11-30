import unittest
from cachetools import LRUCache, cachedmethod, keys

class TestCachedMethodNoCache(unittest.TestCase):
    """Test that cachedmethod works when cache returns None (no caching)."""

    def test_cache_returns_none(self):
        """When cache(self) returns None, method should be called directly each time."""
        call_count = [0]

        class TestClass:

            def __init__(self):
                self.cache = None

            @cachedmethod(lambda self: None)
            def get(self, value):
                call_count[0] += 1
                return value * 2
        obj = TestClass()
        result1 = obj.get(5)
        result2 = obj.get(5)
        result3 = obj.get(10)
        self.assertEqual(result1, 10)
        self.assertEqual(result2, 10)
        self.assertEqual(result3, 20)
        self.assertEqual(call_count[0], 3)

class TestCachedMethodWithLockNoCache(unittest.TestCase):
    """Test that cachedmethod works with lock when cache returns None."""

    def test_locked_cache_returns_none(self):
        """When cache(self) returns None with lock, method should be called directly."""
        call_count = [0]

        def lock(self):
            return None

        class TestClass:

            def __init__(self):
                self.cache = None

            @cachedmethod(lambda self: None, lock=lock)
            def get(self, value):
                call_count[0] += 1
                return value * 2
        obj = TestClass()
        result1 = obj.get(5)
        result2 = obj.get(5)
        self.assertEqual(result1, 10)
        self.assertEqual(result2, 10)
        self.assertEqual(call_count[0], 2)

class TestCachedMethodClear(unittest.TestCase):
    """Test the clear functionality of cachedmethod."""

class TestCachedMethodClearWithLock(unittest.TestCase):
    """Test clear functionality with lock."""

class TestCachedMethodTypedKey(unittest.TestCase):
    """Test cachedmethod with typedmethodkey."""

class TestCachedMethodMultipleCalls(unittest.TestCase):
    """Test cachedmethod with multiple calls to same and different methods."""

    def test_multiple_calls_same_args(self):
        """Same args should return cached value without calling method again."""
        cache = LRUCache(maxsize=5)

        class TestClass:

            def __init__(self):
                self.cache = cache
                self.count = 0

            @cachedmethod(lambda self: self.cache)
            def get(self, value):
                self.count += 1
                return value * 2
        obj = TestClass()
        result1 = obj.get(5)
        result2 = obj.get(5)
        result3 = obj.get(5)
        self.assertEqual(result1, 10)
        self.assertEqual(result2, 10)
        self.assertEqual(result3, 10)
        self.assertEqual(obj.count, 1)

    def test_multiple_calls_different_args(self):
        """Different args should call method and cache separately."""
        cache = LRUCache(maxsize=5)

        class TestClass:

            def __init__(self):
                self.cache = cache
                self.count = 0

            @cachedmethod(lambda self: self.cache)
            def get(self, value):
                self.count += 1
                return value * 2
        obj = TestClass()
        obj.get(5)
        obj.get(10)
        obj.get(5)
        obj.get(10)
        self.assertEqual(obj.count, 2)

class TestCachedMethodClearWithNoneCache(unittest.TestCase):
    """Test clear when cache returns None."""

    def test_clear_with_none_cache(self):
        """When cache is None, clear() should not crash."""
        call_count = [0]

        class TestClass:

            def __init__(self):
                self.cache = None

            @cachedmethod(lambda self: None)
            def get(self, value):
                call_count[0] += 1
                return value * 2

            def cache_clear(self):
                pass
        obj = TestClass()
        result = obj.get(5)
        obj.cache_clear()
        self.assertEqual(result, 10)
        self.assertEqual(call_count[0], 1)
if __name__ == '__main__':
    unittest.main()
