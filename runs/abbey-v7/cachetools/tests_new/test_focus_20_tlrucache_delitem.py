import unittest
from cachetools import TLRUCache
from unittest import mock


class FakeTimer:
    """Fake timer for testing."""
    def __init__(self, start_time=0):
        self.current_time = start_time
    
    def __enter__(self):
        return self.current_time
    
    def __exit__(self, *args):
        pass
    
    def __call__(self):
        return self.current_time


class FakeTTL:
    """Fake TTL that returns a fixed time from now."""
    def __init__(self, ttl_seconds=10):
        self.ttl_seconds = ttl_seconds
    
    def __call__(self, key, value, time):
        return time + self.ttl_seconds


class TLRUCacheDelItemTest(unittest.TestCase):
    """Test TLRUCache.__delitem__ method."""
    
    def test_delete_valid_item(self):
        """Test deleting a valid, non-expired item."""
        cache = TLRUCache(maxsize=2, ttu=FakeTTL(ttl_seconds=100), timer=FakeTimer(0))
        cache[1] = 100
        
        # Get the current time before deletion
        current_time = cache.timer()
        
        # Delete the item
        del cache[1]
        
        # Verify the key is gone
        self.assertNotIn(1, cache)
        self.assertEqual(len(cache), 0)
    
    def test_delete_expired_item_raises_keyerror(self):
        """Test deleting an expired item raises KeyError."""
        cache = TLRUCache(maxsize=2, ttu=FakeTTL(ttl_seconds=1), timer=FakeTimer(0))
        cache[1] = 100
        
        # Advance time past expiry
        cache.timer.current_time = 2  # Now time is 2, expires was 0 + 1 = 1
        
        # Try to delete expired item - should raise KeyError
        with self.assertRaises(KeyError):
            del cache[1]
    
    def test_delete_item_exactly_at_expiry(self):
        """Test deleting an item exactly at its expiry time."""
        cache = TLRUCache(maxsize=2, ttu=FakeTTL(ttl_seconds=10), timer=FakeTimer(0))
        cache[1] = 100
        
        # Time is exactly at expiry (0 + 10 = 10)
        cache.timer.current_time = 10
        
        # Should be able to delete (time <= expires is True)
        del cache[1]
        self.assertNotIn(1, cache)
    
    def test_delete_item_just_after_expiry(self):
        """Test deleting an item just after its expiry time."""
        cache = TLRUCache(maxsize=2, ttu=FakeTTL(ttl_seconds=10), timer=FakeTimer(0))
        cache[1] = 100
        
        # Time is just past expiry (0 + 10 = 10, now is 10.1)
        cache.timer.current_time = 10.1
        
        # Should raise KeyError (time > expires)
        with self.assertRaises(KeyError):
            del cache[1]
    
    def test_delete_nonexistent_key_raises_keyerror(self):
        """Test deleting a key that was never added raises KeyError."""
        cache = TLRUCache(maxsize=2, ttu=FakeTTL(ttl_seconds=100), timer=FakeTimer(0))
        
        # Try to delete a key that doesn't exist
        with self.assertRaises(KeyError):
            del cache[999]
    
    def test_delete_item_at_maxsize(self):
        """Test deleting an item when cache is at maxsize."""
        cache = TLRUCache(maxsize=2, ttu=FakeTTL(ttl_seconds=100), timer=FakeTimer(0))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3  # Should evict 1 (LRU)
        
        # Now delete key 2
        del cache[2]
        
        # Verify 2 is gone
        self.assertNotIn(2, cache)
        self.assertIn(1, cache)
        self.assertIn(3, cache)
        self.assertEqual(len(cache), 2)
    
    def test_delete_from_empty_cache_raises_keyerror(self):
        """Test deleting from an empty cache raises KeyError."""
        cache = TLRUCache(maxsize=2, ttu=FakeTTL(ttl_seconds=100), timer=FakeTimer(0))
        
        # Cache is empty, try to delete
        with self.assertRaises(KeyError):
            del cache[1]
    
    def test_delete_item_then_add_again(self):
        """Test deleting an item and adding it back."""
        cache = TLRUCache(maxsize=2, ttu=FakeTTL(ttl_seconds=100), timer=FakeTimer(0))
        cache[1] = 100
        
        # Delete the item
        del cache[1]
        
        # Add it back
        cache[1] = 200
        
        # Verify it's there with new value
        self.assertEqual(cache[1], 200)
        self.assertIn(1, cache)
        self.assertEqual(len(cache), 1)
    
    def test_delete_multiple_items(self):
        """Test deleting multiple items from cache."""
        cache = TLRUCache(maxsize=5, ttu=FakeTTL(ttl_seconds=100), timer=FakeTimer(0))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        cache[4] = 4
        cache[5] = 5
        
        # Delete multiple items
        del cache[1]
        del cache[3]
        del cache[5]
        
        # Verify remaining items
        self.assertNotIn(1, cache)
        self.assertNotIn(3, cache)
        self.assertNotIn(5, cache)
        self.assertIn(2, cache)
        self.assertIn(4, cache)
        self.assertEqual(len(cache), 2)


if __name__ == '__main__':
    unittest.main()