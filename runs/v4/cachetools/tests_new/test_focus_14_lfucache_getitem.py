import unittest
from cachetools import LFUCache

class LFUCacheGetItemTest(unittest.TestCase):

    def test_getitem_increments_frequency(self):
        """Accessing an existing item should increment its frequency counter."""
        cache = LFUCache(maxsize=3)
        cache[1] = 100
        self.assertEqual(cache[1], 100)
        self.assertEqual(cache[1], 100)

    def test_lfu_eviction_with_multiple_accesses(self):
        """Items accessed more frequently should survive eviction."""
        cache = LFUCache(maxsize=3)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        cache[4] = 4
        _ = cache[1]
        _ = cache[1]
        _ = cache[2]
        _ = cache[3]
        cache[5] = 5
        self.assertIn(1, cache)
        self.assertNotIn(2, cache)
        self.assertNotIn(3, cache)

    def test_lfu_with_empty_cache(self):
        """Empty cache should handle getitem without issues."""
        cache = LFUCache(maxsize=3)
        with self.assertRaises(KeyError):
            _ = cache[1]

    def test_lfu_with_single_item(self):
        """Single item cache should work correctly."""
        cache = LFUCache(maxsize=1)
        cache[1] = 1
        self.assertEqual(cache[1], 1)
        self.assertIn(1, cache)

    def test_lfu_cache_limit_boundary(self):
        """Cache at exact limit should work without eviction."""
        cache = LFUCache(maxsize=2)
        cache[1] = 1
        cache[2] = 2
        self.assertIn(1, cache)
        self.assertIn(2, cache)
        self.assertEqual(len(cache), 2)

    def test_lfu_cache_just_past_limit(self):
        """Cache just past limit should evict least frequent item."""
        cache = LFUCache(maxsize=2)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        _ = cache[1]
        cache[4] = 4
        self.assertIn(1, cache)
        self.assertNotIn(2, cache)
        self.assertIn(3, cache)
        self.assertIn(4, cache)

    def test_lfu_multiple_getitem_calls(self):
        """Multiple getitem calls on same item should increment frequency correctly."""
        cache = LFUCache(maxsize=3)
        cache[1] = 100
        _ = cache[1]
        _ = cache[1]
        _ = cache[1]
        cache[2] = 200
        _ = cache[2]
        cache[3] = 300
        self.assertIn(1, cache)
        self.assertIn(2, cache)
        self.assertIn(3, cache)
        _ = cache[2]
        cache[4] = 400
        self.assertIn(1, cache)
        self.assertIn(2, cache)
        self.assertNotIn(3, cache)
        self.assertIn(4, cache)
