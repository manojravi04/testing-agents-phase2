"""Tests for LFUCache - detecting bugs in counter logic."""

import unittest
from cachetools import LFUCache


class LFUCacheTest(unittest.TestCase):
    """Test cases for LFUCache counter behavior."""

    def test_get_increments_counter(self):
        """Accessing an item should increase its frequency count.
        
        [docs/index.rst] This class counts how often an item is retrieved.
        """
        cache = LFUCache(maxsize=3)
        cache[1] = 1
        cache[2] = 2
        
        _ = cache[1]
        _ = cache[1]
        _ = cache[2]
        
        key, _ = cache.popitem()
        self.assertEqual(key, 2)


    def test_most_common_returns_least_used(self):
        """popitem should return the least frequently used item.
        
        [docs/index.rst] This class discards the items used least often.
        """
        cache = LFUCache(maxsize=3)
        
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        
        _ = cache[1]
        _ = cache[1]
        
        key, _ = cache.popitem()
        self.assertNotEqual(key, 1)

    def test_counter_after_multiple_gets(self):
        """After multiple gets, the counter should reflect access count.
        
        [docs/index.rst] This class counts how often an item is retrieved.
        """
        cache = LFUCache(maxsize=3)
        cache[1] = 1
        cache[2] = 2
        
        _ = cache[1]
        _ = cache[1]
        _ = cache[1]
        _ = cache[2]
        
        key, _ = cache.popitem()
        self.assertEqual(key, 2)













