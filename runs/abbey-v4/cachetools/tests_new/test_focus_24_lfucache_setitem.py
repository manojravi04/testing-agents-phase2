import unittest
from cachetools import LFUCache

class LFUCacheSetItemTest(unittest.TestCase):
    """Test LFUCache.__setitem__ behavior."""

    def test_setitem_basic(self):
        """Test basic setitem with maxsize=3."""
        cache = LFUCache(maxsize=3)
        cache[1] = 100
        self.assertEqual(cache[1], 100)
        self.assertEqual(len(cache), 1)

    def test_setitem_multiple_items(self):
        """Test setitem with multiple items."""
        cache = LFUCache(maxsize=3)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        self.assertEqual(len(cache), 3)
        self.assertEqual(cache[1], 1)
        self.assertEqual(cache[2], 2)
        self.assertEqual(cache[3], 3)

    def test_setitem_eviction_on_fill(self):
        """Test that items are evicted when cache is full."""
        cache = LFUCache(maxsize=2)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        self.assertEqual(len(cache), 2)
        self.assertIn(3, cache)

    def test_setitem_counter_zero(self):
        """Test behavior when counter reaches zero."""
        cache = LFUCache(maxsize=1)
        cache[1] = 1
        _ = cache[1]
        _ = cache[1]
        cache[2] = 2
        self.assertEqual(len(cache), 1)
        self.assertIn(2, cache)
        self.assertNotIn(1, cache)

    def test_setitem_empty_cache(self):
        """Test setitem on completely empty cache."""
        cache = LFUCache(maxsize=3)
        cache[1] = 100
        self.assertEqual(len(cache), 1)
        self.assertEqual(cache[1], 100)

    def test_setitem_replacement_scenario(self):
        """Test multiple setitem calls with evictions."""
        cache = LFUCache(maxsize=3)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        _ = cache[1]
        _ = cache[2]
        cache[4] = 4
        self.assertEqual(len(cache), 3)
        self.assertIn(1, cache)
        self.assertIn(2, cache)
        self.assertIn(4, cache)
        self.assertNotIn(3, cache)

    def test_setitem_boundary_maxsize(self):
        """Test behavior at exact maxsize boundary."""
        cache = LFUCache(maxsize=1)
        cache[1] = 1
        self.assertEqual(len(cache), 1)
        cache[2] = 2
        self.assertEqual(len(cache), 1)
        self.assertIn(2, cache)
        self.assertNotIn(1, cache)
if __name__ == '__main__':
    unittest.main()
