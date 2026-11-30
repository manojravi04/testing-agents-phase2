import unittest

# Fake timer class
class Timer:
    def __init__(self):
        self.ticks = 0

    def tick(self):
        self.ticks += 1

# Helper classes from the project tests
class CountedLock:
    def __init__(self):
        self.count = 0

    def __enter__(self):
        self.count += 1

    def __exit__(self, *exc):
        pass


def dummy_func(*args, **kwargs):
    """A simple function for testing"""
    return args + tuple(kwargs.items())


class TestCachedNoneCache(unittest.TestCase):
    """Tests for cached with cache=None"""

    def test_none_cache_misses_increments_by_one(self):
        """When cache is None, each call should increment misses by 1"""
        from cachetools import cached
        wrapper = cached(None, info=True)(dummy_func)
        wrapper(0)
        wrapper(1)
        info = wrapper.cache_info()
        # With cache=None, every call is a miss
        self.assertEqual(info, (0, 2, 0, 1))  # 2 calls, 2 misses


    def test_none_cache_clear_resets_counters(self):
        """When cache is None, cache_clear should reset hits and misses to 0"""
        from cachetools import cached
        wrapper = cached(None, info=True)(dummy_func)
        wrapper(0)
        wrapper(1)
        wrapper.cache_clear()
        info = wrapper.cache_info()
        # After clear, both hits and misses should be 0
        self.assertEqual(info, (0, 0, 0, 1))


class TestCachedDictCacheNoLock(unittest.TestCase):
    """Tests for cached with dict cache and no lock"""

    def test_dict_cache_hit_increments_hits(self):
        """When using dict cache without lock, cache hits should increment hits by 1"""
        from cachetools import cached
        cache = {}
        wrapper = cached(cache, info=True)(dummy_func)
        wrapper(0)  # miss, stores in cache
        wrapper(0)  # hit, should increment hits
        info = wrapper.cache_info()
        # After 2 calls with same key: 1 hit, 1 miss
        self.assertEqual(info, (1, 1, None, 1))



    def test_dict_cache_hit_count_after_multiple_hits(self):
        """When using dict cache without lock, multiple hits should increment hits each time"""
        from cachetools import cached
        cache = {}
        wrapper = cached(cache, info=True)(dummy_func)
        wrapper(0)  # miss
        wrapper(0)  # hit
        wrapper(0)  # hit
        info = wrapper.cache_info()
        # After 3 calls: 2 hits, 1 miss
        self.assertEqual(info, (2, 1, None, 1))




class TestCachedInfoDecorator(unittest.TestCase):
    """Tests for cached decorator info parameter"""

    def test_info_decorator_with_none_cache(self):
        """When info=True and cache=None, cache_info returns (hits, misses, 0, 1)"""
        from cachetools import cached
        wrapper = cached(None, info=True)(dummy_func)
        info_before = wrapper.cache_info()
        self.assertEqual(info_before, (0, 0, 0, 1))
        wrapper(0)
        info_after = wrapper.cache_info()
        self.assertEqual(info_after, (0, 1, 0, 1))

    def test_info_decorator_with_dict_cache_no_lock(self):
        """When info=True and dict cache without lock, cache_info returns (hits, misses, None, len)"""
        from cachetools import cached
        cache = {}
        wrapper = cached(cache, info=True)(dummy_func)
        info_before = wrapper.cache_info()
        self.assertEqual(info_before, (0, 0, None, 0))
        wrapper(0)
        info_after = wrapper.cache_info()
        self.assertEqual(info_after, (0, 1, None, 1))
        wrapper(0)
        info_after2 = wrapper.cache_info()
        self.assertEqual(info_after2, (1, 1, None, 1))







class TestCachedKeyFunction(unittest.TestCase):
    """Tests for cached decorator key function"""

    def test_custom_key_function(self):
        """When custom key function is provided, it should be used for caching"""
        from cachetools import cached
        cache = {}
        def custom_key(*args, **kwargs):
            return str(args[0])
        wrapper = cached(cache, info=True, key=custom_key)(dummy_func)
        wrapper(0)
        wrapper(0)  # same key
        info = wrapper.cache_info()
        self.assertEqual(info, (1, 1, None, 1))

    def test_default_key_function(self):
        """When default key function is used, tuple of args and kwargs is cached"""
        from cachetools import cached
        cache = {}
        wrapper = cached(cache, info=True)(dummy_func)
        wrapper(0)
        wrapper(0)  # same args
        info = wrapper.cache_info()
        self.assertEqual(info, (1, 1, None, 1))
        wrapper(1)  # different args
        info = wrapper.cache_info()
        self.assertEqual(info, (1, 2, None, 2))


if __name__ == '__main__':
    unittest.main()
