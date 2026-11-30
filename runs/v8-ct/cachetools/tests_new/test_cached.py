"""Tests for cached decorator bugs.

# line 664: reached by cached with plain dict; documented result: maxsize=None, currsize=len(dict)
# line 670: reached by cached(cache=None); documented result: misses += 1 (not 2)
# line 675: reached by cached(cache=None); documented result: hits=misses=0 after clear (not 1)
# line 686: reached by cached with lock=None; documented result: hits += 1 (not 0)
# line 700: reached by cached with lock=None; documented result: hits=misses=0 after clear
"""

import unittest
from cachetools import cached


class CountedLock:
    """Lock that counts context manager usage."""
    def __init__(self):
        self.count = 0

    def __enter__(self):
        self.count += 1

    def __exit__(self, *exc):
        pass


class CachedDecoratorTests(unittest.TestCase):
    """Tests for the cached decorator."""



    def test_none_cache_misses_increment(self):
        """Test that None cache increments misses by 1.
        
        When cache is None, each call should increment misses by 1.
        """
        @cached(cache=None, info=True)
        def f():
            return 1
        
        f()
        info = f.cache_info()
        self.assertEqual(info.misses, 1)

    def test_none_cache_clear_resets(self):
        """Test that None cache clear resets hits and misses to 0.
        
        After clear, hits and misses should both be 0.
        """
        @cached(cache=None, info=True)
        def f():
            return 1
        
        f()
        f.cache_clear()
        info = f.cache_info()
        self.assertEqual(info.hits, 0)
        self.assertEqual(info.misses, 0)

    def test_none_cache_lock_misses_increment(self):
        """Test that None cache with lock increments misses by 1.
        
        When cache is None and lock is provided, misses should increment by 1.
        """
        lock = CountedLock()
        
        @cached(cache=None, lock=lock, info=True)
        def f():
            return 1
        
        f()
        info = f.cache_info()
        self.assertEqual(info.misses, 1)

    def test_lock_none_cache_hits_increment(self):
        """Test that lock=None cache increments hits by 1.
        
        When lock is None, hits should increment by 1 on cache hit.
        """
        cache = {}
        
        @cached(cache=cache, lock=None, info=True)
        def f():
            return 1
        
        f()  # miss
        f()  # hit
        info = f.cache_info()
        self.assertEqual(info.hits, 1)


