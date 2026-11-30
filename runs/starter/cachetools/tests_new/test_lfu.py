import unittest

from cachetools import LFUCache


class LFUCacheTest(unittest.TestCase):
    def test_lfu_basic(self):
        """LFU cache should evict the least frequently used item."""
        cache = LFUCache(maxsize=2)
        
        # Add items
        cache[1] = 1
        cache[2] = 2
        
        # Access item 1 multiple times
        cache[1]
        cache[1]
        cache[1]
        
        # Add new item - should evict item 2 (least frequently used)
        cache[3] = 3
        self.assertEqual(len(cache), 2)
        self.assertIn(1, cache)  # Most frequently used
        self.assertNotIn(2, cache)  # Least frequently used
        self.assertIn(3, cache)
    
    def test_lfu_update(self):
        """LFU cache should update frequency when accessing an item."""
        cache = LFUCache(maxsize=2)
        
        # Add items
        cache[1] = 1
        cache[2] = 2
        
        # Access item 2 once
        cache[2]
        
        # Access item 1 once
        cache[1]
        
        # Now both items have frequency 1
        # Add new item - should evict one of them (implementation dependent)
        cache[3] = 3
        self.assertEqual(len(cache), 2)
    
    def test_lfu_counter_initialization(self):
        """Test that LFU counter is initialized correctly for new items."""
        cache = LFUCache(maxsize=2)
        
        # Add item 1
        cache[1] = 1
        
        # Add item 2
        cache[2] = 2
        
        # Access item 1
        cache[1]
        
        # Add item 3 - should evict item 2 (less frequently used)
        cache[3] = 3
        self.assertEqual(len(cache), 2)
        self.assertIn(1, cache)
        self.assertNotIn(2, cache)
        self.assertIn(3, cache)


if __name__ == '__main__':
    unittest.main()
