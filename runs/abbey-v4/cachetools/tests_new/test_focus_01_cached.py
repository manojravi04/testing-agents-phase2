import unittest
import cachetools
import cachetools.keys

class TestCached(unittest.TestCase):

    def test_cache_none_info_true_calls(self):
        """Test cache=None with info=True - covers misses += 2 on each call"""
        calls = []

        @cachetools.cached(cache=None, info=True)
        def func(x):
            calls.append(x)
            return x * 2
        result1 = func(1)
        result2 = func(2)
        self.assertEqual(result1, 2)
        self.assertEqual(result2, 4)
        self.assertEqual(len(calls), 2)

    def test_cache_dict_info_true_cache_info(self):
        """Test dict cache with info=True - verify cache_info() works"""
        cache = {}

        @cachetools.cached(cache=cache, lock=None, info=True)
        def func(x):
            return x * 2
        func(1)
        info = func.cache_info()
        self.assertIsNotNone(info)
        self.assertEqual(info.hits, 0)
        self.assertEqual(info.misses, 1)

    def test_cache_dict_info_true_second_call_hit(self):
        """Test dict cache with info=True - verify hit on second call"""
        cache = {}

        @cachetools.cached(cache=cache, lock=None, info=True)
        def func(x):
            return x * 2
        func(1)
        func(1)
        info = func.cache_info()
        self.assertEqual(info.hits, 1)
        self.assertEqual(info.misses, 1)

    def test_cache_dict_info_true_third_call_hit(self):
        """Test dict cache with info=True - verify hit on third call"""
        cache = {}

        @cachetools.cached(cache=cache, lock=None, info=True)
        def func(x):
            return x * 2
        func(1)
        func(1)
        func(1)
        info = func.cache_info()
        self.assertEqual(info.hits, 2)
        self.assertEqual(info.misses, 1)

    def test_cache_lru_info_true(self):
        """Test LRU cache with info=True - verify basic functionality"""
        cache = cachetools.LRUCache(maxsize=2)

        @cachetools.cached(cache=cache, info=True)
        def func(x):
            return x * 2
        result1 = func(1)
        self.assertEqual(result1, 2)
        result2 = func(2)
        self.assertEqual(result2, 4)
        self.assertEqual(len(cache), 2)

    def test_cache_lru_info_true_cache_clear(self):
        """Test LRU cache with info=True and lock=None - verify cache_clear"""
        cache = cachetools.LRUCache(maxsize=2)

        @cachetools.cached(cache=cache, lock=None, info=True)
        def func(x):
            return x * 2
        func(1)
        func(2)
        self.assertEqual(len(cache), 2)
        func.cache_clear()
        self.assertEqual(len(cache), 0)
if __name__ == '__main__':
    unittest.main()
