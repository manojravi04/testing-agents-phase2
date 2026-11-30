import unittest
import cachetools

class TestCachedNoneInfo(unittest.TestCase):
    """Test cached decorator with cache=None and info=True edge cases."""

    def test_cache_none_info_hits_misses(self):
        """Test that misses are incremented correctly when cache is None and info=True.
        
        When cache=None and info=True, each call to the wrapped function should
        increment misses by 2 (line 670). This tests the mutation-prone += 2.
        
        Step-by-step:
        - First call: misses += 2, so misses = 2
        - Second call: misses += 2, so misses = 4
        """
        cache = None
        info_calls = [0]

        @cachetools.cached(cache, info=True)
        def func(x):
            return x * 2
        result1 = func(1)
        result2 = func(2)
        self.assertEqual(result1, 2)
        self.assertEqual(result2, 4)
        info = func.cache_info()
        self.assertEqual(info.misses, 4)

    def test_cache_none_info_cache_clear(self):
        """Test cache_clear() when cache=None and info=True.
        
        When cache=None and info=True, cache_clear() sets hits=misses=1 (line 675).
        This tests the mutation-prone 1 -> 2 change.
        """
        cache = None

        @cachetools.cached(cache, info=True)
        def func(x):
            return x * 2
        func(1)
        func(2)
        info_before = func.cache_info()
        func.cache_clear()
        info_after = func.cache_info()
        self.assertEqual(info_after.hits, 1)
        self.assertEqual(info_after.misses, 1)

    def test_cache_none_info_cache_info_after_clear(self):
        """Test cache_info() returns correct values after cache_clear.
        
        After cache_clear() with cache=None and info=True,
        cache_info() should return _CacheInfo(1, 1, 0, 1).
        """
        cache = None

        @cachetools.cached(cache, info=True)
        def func(x):
            return x * 2
        func.cache_clear()
        info = func.cache_info()
        self.assertEqual(info.hits, 1)
        self.assertEqual(info.misses, 1)
        self.assertEqual(info.maxsize, 0)
        self.assertEqual(info.currsize, 1)

class TestCachedLockNoneInfo(unittest.TestCase):
    """Test cached decorator with lock=None and info=True edge cases."""

    def test_cache_lock_none_info_hits_count(self):
        """Test that hits are counted correctly when lock=None and info=True.
        
        When lock=None and info=True, on cache hit, hits += 0 (line 686).
        This tests the mutation-prone += 0.
        
        Step-by-step:
        - First call: misses += 1 (miss), then cache[k] = v
        - Second call: hits += 0 (hit), return cached value
        """
        cache = {}

        @cachetools.cached(cache, lock=None, info=True)
        def func(x):
            return x * 2
        result1 = func(1)
        self.assertEqual(result1, 2)
        result2 = func(1)
        self.assertEqual(result2, 2)
        info = func.cache_info()
        self.assertEqual(info.hits, 1)
        self.assertEqual(info.misses, 1)

    def test_cache_lock_none_info_misses_count(self):
        """Test that misses are counted correctly when lock=None and info=True.
        
        Step-by-step:
        - First call: miss, misses += 1
        - Second call with different key: miss, misses += 1
        """
        cache = {}

        @cachetools.cached(cache, lock=None, info=True)
        def func(x):
            return x * 2
        func(1)
        func(2)
        info = func.cache_info()
        self.assertEqual(info.misses, 2)

class TestCachedWithLockInfo(unittest.TestCase):
    """Test cached decorator with lock and info=True edge cases."""

class TestCachedCacheMappingInfo(unittest.TestCase):
    """Test cached decorator with cache as Mapping and info=True."""
if __name__ == '__main__':
    unittest.main()
