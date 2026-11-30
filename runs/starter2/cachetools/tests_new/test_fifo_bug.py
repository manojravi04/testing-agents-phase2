"""Tests for FIFOCache FIFO behavior."""

import unittest

from cachetools import FIFOCache


class FIFOCacheTest(unittest.TestCase):
    def test_fifo_access_does_not_change_order(self):
        """FIFO cache should evict based on insertion order, not access order.
        
        According to the documentation: "This class evicts items in the order
        they were added to make space when necessary."
        
        Accessing an item should NOT change its position in the FIFO order.
        """
        cache = FIFOCache(maxsize=2)
        
        # Insert three items
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        
        # Item 1 should be evicted (first inserted)
        self.assertNotIn(1, cache)
        self.assertIn(2, cache)
        self.assertIn(3, cache)
        
        # Access item 2 - this should NOT change its position in FIFO order
        _ = cache[2]
        
        # Insert a new item - should evict item 3 (last inserted), not item 2
        cache[4] = 4
        self.assertIn(2, cache)
        self.assertIn(4, cache)
        self.assertNotIn(3, cache)
        self.assertNotIn(1, cache)


if __name__ == "__main__":
    unittest.main()
