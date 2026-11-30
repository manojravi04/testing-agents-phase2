import unittest
import math
from cachetools import TTLCache

class MockTimer:
    """Mock timer that returns a fixed value."""

    def __init__(self, start_time=0):
        self.current_time = start_time

    def __call__(self):
        return self.current_time

class TestTTLCacheDelitem(unittest.TestCase):

    def test_delete_valid_item(self):
        """Test deleting an item that hasn't expired yet."""
        timer = MockTimer(start_time=100)
        cache = TTLCache(maxsize=10, ttl=50, timer=timer)
        cache['key'] = 'value'
        del cache['key']
        self.assertNotIn('key', cache)

    def test_delete_at_exact_expiration_boundary(self):
        """Test deleting an item exactly at its expiration time (boundary test)."""
        timer = MockTimer(start_time=150)
        cache = TTLCache(maxsize=10, ttl=50, timer=timer)
        cache['key'] = 'value'
        del cache['key']
        self.assertNotIn('key', cache)

    def test_delete_just_after_expiration(self):
        """Test deleting an item just after its expiration time."""
        timer = MockTimer(start_time=151)
        cache = TTLCache(maxsize=10, ttl=50, timer=timer)
        cache['key'] = 'value'
        with self.assertRaises(KeyError):
            del cache['key']

    def test_delete_with_zero_ttl(self):
        """Test deleting an item with zero TTL (expires immediately)."""
        timer = MockTimer(start_time=100)
        cache = TTLCache(maxsize=10, ttl=0, timer=timer)
        cache['key'] = 'value'
        del cache['key']
        self.assertNotIn('key', cache)

    def test_delete_with_negative_ttl(self):
        """Test deleting an item with negative TTL (already expired)."""
        timer = MockTimer(start_time=100)
        cache = TTLCache(maxsize=10, ttl=-10, timer=timer)
        cache['key'] = 'value'
        with self.assertRaises(KeyError):
            del cache['key']

    def test_delete_multiple_items_mixed_validity(self):
        """Test deleting multiple items where some are valid and some expired."""
        timer = MockTimer(start_time=100)
        cache = TTLCache(maxsize=10, ttl=30, timer=timer)
        cache['key1'] = 'value1'
        cache['key2'] = 'value2'
        cache['key3'] = 'value3'
        del cache['key1']
        self.assertIn('key2', cache)
        self.assertIn('key3', cache)
        timer.current_time = 131
        with self.assertRaises(KeyError):
            del cache['key2']
        self.assertIn('key3', cache)

    def test_delete_with_infinite_ttl(self):
        """Test deleting an item with infinite TTL (never expires)."""
        timer = MockTimer(start_time=1000)
        cache = TTLCache(maxsize=10, ttl=float('inf'), timer=timer)
        cache['key'] = 'value'
        del cache['key']
        self.assertNotIn('key', cache)
if __name__ == '__main__':
    unittest.main()
