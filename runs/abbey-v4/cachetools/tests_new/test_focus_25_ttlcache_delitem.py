"""Tests for TTLCache.__delitem__ focusing on expiration logic."""
import unittest
from cachetools import TTLCache

class FakeTimer:
    """Fake timer that returns a fixed value."""

    def __init__(self, value):
        self.value = value

    def __call__(self):
        return self.value

class TestTTLCacheDelitem(unittest.TestCase):
    """Test TTLCache.__delitem__ method."""

    def test_delitem_success_within_ttl(self):
        """Deleting an item before TTL expires should succeed."""
        cache = TTLCache(maxsize=2, ttl=10, timer=FakeTimer(5))
        cache['key'] = 'value'
        del cache['key']
        self.assertNotIn('key', cache)

    def test_delitem_boundary_exactly_at_ttl(self):
        """Deleting an item exactly at TTL boundary should succeed."""
        cache = TTLCache(maxsize=2, ttl=10, timer=FakeTimer(10))
        cache['key'] = 'value'
        del cache['key']
        self.assertNotIn('key', cache)

    def test_delitem_boundary_just_past_ttl(self):
        """Deleting an item just past TTL should raise KeyError."""
        cache = TTLCache(maxsize=2, ttl=10, timer=FakeTimer(10.1))
        cache['key'] = 'value'
        with self.assertRaises(KeyError):
            del cache['key']

    def test_delitem_nonexistent_key(self):
        """Deleting a nonexistent key should raise KeyError."""
        cache = TTLCache(maxsize=2, ttl=10, timer=FakeTimer(5))
        with self.assertRaises(KeyError):
            del cache['missing']

    def test_delitem_zero_ttl(self):
        """Item with zero TTL expires immediately."""
        cache = TTLCache(maxsize=2, ttl=0, timer=FakeTimer(5))
        cache['key'] = 'value'
        del cache['key']
        self.assertNotIn('key', cache)

    def test_delitem_negative_ttl(self):
        """Item with negative TTL expires immediately."""
        cache = TTLCache(maxsize=2, ttl=-10, timer=FakeTimer(5))
        cache['key'] = 'value'
        with self.assertRaises(KeyError):
            del cache['key']

    def test_delitem_with_float_ttl(self):
        """Deleting item with float TTL works correctly."""
        cache = TTLCache(maxsize=2, ttl=5.5, timer=FakeTimer(5.5))
        cache['key'] = 'value'
        del cache['key']
        self.assertNotIn('key', cache)
if __name__ == '__main__':
    unittest.main()
