import unittest
from cachetools import MRUCache


class MRUCacheGetItemTest(unittest.TestCase):
    """Tests for MRUCache.__getitem__ method."""

    def test_getitem_existing_key(self):
        """Accessing an existing key should return the value and mark it as MRU."""
        cache = MRUCache(maxsize=3)
        cache[1] = 100
        cache[2] = 200
        cache[3] = 300
        
        # Access key 2 to make it MRU
        value = cache[2]
        self.assertEqual(value, 200)
        
        # Now access key 1 to make it MRU
        value = cache[1]
        self.assertEqual(value, 100)
        
        # Access key 3 to make it MRU
        value = cache[3]
        self.assertEqual(value, 300)

    def test_getitem_nonexisting_key(self):
        """Accessing a non-existing key should raise KeyError."""
        cache = MRUCache(maxsize=3)
        
        with self.assertRaises(KeyError):
            cache[999]

    def test_getitem_empty_cache(self):
        """Getting from empty cache should raise KeyError."""
        cache = MRUCache(maxsize=3)
        
        with self.assertRaises(KeyError):
            cache[1]

    def test_getitem_at_boundary(self):
        """Test with cache at exactly maxsize."""
        cache = MRUCache(maxsize=2)
        cache[1] = 100
        cache[2] = 200
        
        # Access key 1 to make it MRU
        value = cache[1]
        self.assertEqual(value, 100)
        
        # Access key 2 to make it MRU
        value = cache[2]
        self.assertEqual(value, 200)

    def test_getitem_affects_eviction_order(self):
        """Accessing items should affect which items get evicted."""
        cache = MRUCache(maxsize=2)
        cache[1] = 100
        cache[2] = 200
        cache[3] = 300  # Should evict key 1 (oldest, never accessed)
        
        # Now access key 2 to make it MRU
        value = cache[2]
        self.assertEqual(value, 200)
        
        # Add another item - should evict key 3 (oldest after access to 2)
        cache[4] = 400
        
        # Key 3 should be gone, key 4 should be present
        self.assertNotIn(3, cache)
        self.assertIn(4, cache)

    def test_getitem_multiple_accesses(self):
        """Multiple accesses to same key should keep it as MRU."""
        cache = MRUCache(maxsize=3)
        cache[1] = 100
        cache[2] = 200
        cache[3] = 300
        
        # Access key 1 multiple times
        cache[1]
        cache[1]
        cache[1]
        
        # Add new item - key 2 should be evicted (oldest, key 3 was accessed last)
        cache[4] = 400
        
        self.assertNotIn(2, cache)
        self.assertIn(1, cache)
        self.assertIn(3, cache)
        self.assertIn(4, cache)

    def test_getitem_preserves_value(self):
        """Getting an item should preserve the original value."""
        cache = MRUCache(maxsize=3)
        cache[1] = 100
        cache[2] = 200
        
        # Get item multiple times
        self.assertEqual(cache[1], 100)
        self.assertEqual(cache[2], 200)
        self.assertEqual(cache[1], 100)

    def test_getitem_with_different_values(self):
        """Test with various value types."""
        cache = MRUCache(maxsize=3)
        cache[1] = "string"
        cache[2] = 123
        cache[3] = [1, 2, 3]
        
        value = cache[2]
        self.assertEqual(value, 123)
        
        value = cache[3]
        self.assertEqual(value, [1, 2, 3])


if __name__ == '__main__':
    unittest.main()