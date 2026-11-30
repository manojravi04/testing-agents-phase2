import unittest

from cachetools import FIFOCache


class FIFOCacheTest(unittest.TestCase):
    def test_fifo_update_does_not_change_order(self):
        """FIFO cache should evict the oldest item, not the most recently updated one."""
        cache = FIFOCache(maxsize=2)
        
        # Add items in order
        cache[1] = 1  # First inserted
        cache[2] = 2  # Second inserted
        cache[3] = 3  # Evicts 1, cache now has [2, 3]
        
        self.assertEqual(len(cache), 2)
        self.assertIn(2, cache)
        self.assertIn(3, cache)
        self.assertNotIn(1, cache)
        
        # Update item 2 (existing item)
        cache[2] = 20
        
        # In proper FIFO, item 2 should stay in its position (second)
        # Item 3 should still be in the cache (not evicted)
        # The cache should still have [2, 3]
        self.assertEqual(len(cache), 2)
        self.assertIn(2, cache)
        self.assertIn(3, cache)
        
        # Now add item 4 - should evict item 2 (oldest), not item 3
        cache[4] = 4
        self.assertEqual(len(cache), 2)
        self.assertNotIn(2, cache)  # Item 2 should be evicted (oldest)
        self.assertIn(3, cache)  # Item 3 should still be there
        self.assertIn(4, cache)
    
    def test_fifo_eviction_order(self):
        """Test that FIFO evicts in insertion order, not access order."""
        cache = FIFOCache(maxsize=3)
        
        # Add items
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3  # Evicts 1, cache has [2, 3]
        
        # Access item 2 multiple times
        cache[2]
        cache[2]
        cache[2]
        
        # Add new item - should still evict 2 (oldest remaining), not 3
        cache[4] = 4
        self.assertEqual(len(cache), 2)
        self.assertNotIn(2, cache)  # Item 2 should be evicted (oldest)
        self.assertIn(3, cache)  # Item 3 should still be there
        self.assertIn(4, cache)


if __name__ == '__main__':
    unittest.main()
