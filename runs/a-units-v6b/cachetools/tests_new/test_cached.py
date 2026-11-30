"""Tests for cached decorator bugs.

# line 664: reached by cached(cache={}); documented result: _CacheInfo(0, 0, 0, 1)
# line 670: reached by cached(cache=None); documented result: misses += 1 per call
# line 675: reached by cached(cache=None).cache_clear(); documented result: hits=misses=0
# line 686: reached by cached(cache=dict(), lock=None); documented result: hits += 1 on hit
# line 700: reached by cached(cache=dict(), lock=None).cache_clear(); documented result: hits=misses=0
"""

import unittest
from cachetools import cached


class TestCachedCacheNone(unittest.TestCase):
    """Tests for cached decorator with cache=None"""
    
    
    def test_cache_info_after_calls(self):
        """After calls, misses should increment by 1 per call
        Bug: line 670 has misses += 2 instead of misses += 1
        """
        @cached(cache=None, info=True)
        def func(x):
            return x
        
        func(1)
        info = func.cache_info()
        self.assertEqual(info, (0, 1, 0, 1))
        
        func(2)
        info = func.cache_info()
        self.assertEqual(info, (0, 2, 0, 1))
    








class CountedLock:
    """Lock that counts how many times __enter__ is called"""
    def __init__(self):
        self.count = 0
    
    def __enter__(self):
        self.count += 1
    
    def __exit__(self, *exc):
        pass














if __name__ == '__main__':
    unittest.main()
