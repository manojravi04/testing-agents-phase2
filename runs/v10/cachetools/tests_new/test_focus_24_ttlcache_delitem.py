import math
import unittest
from cachetools import TTLCache

class FakeTimer:
    """Fake timer that returns a fixed value."""

    def __init__(self, start_time=0):
        self._time = start_time

    def __call__(self):
        return self._time

class TTLCacheDelItemTest(unittest.TestCase):
    """Tests for TTLCache.__delitem__ focusing on unchecked lines."""

    def test_delete_item_not_expired(self):
        """Deleting a non-expired item should succeed."""
        timer = FakeTimer(start_time=0)
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        cache['key'] = 'value'
        del cache['key']
        self.assertNotIn('key', cache)

    def test_delete_item_at_exact_expiry_boundary(self):
        """
        Testing the boundary case where timer() == link.expires.
        The unchecked line uses <=, so at exact expiry it should NOT raise KeyError.
        """
        timer = FakeTimer(start_time=5)
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        cache['key'] = 'value'
        del cache['key']
        self.assertNotIn('key', cache)

    def test_delete_item_just_before_expiry(self):
        """Deleting an item just before its expiry should succeed."""
        timer = FakeTimer(start_time=4.9999)
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        cache['key'] = 'value'
        del cache['key']
        self.assertNotIn('key', cache)

    def test_delete_empty_cache_raises_keyerror(self):
        """Deleting from an empty cache should raise KeyError."""
        timer = FakeTimer(start_time=0)
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        with self.assertRaises(KeyError):
            del cache['nonexistent']

    def test_delete_single_item_cache(self):
        """Deleting the only item in a cache."""
        timer = FakeTimer(start_time=0)
        cache = TTLCache(maxsize=1, ttl=10, timer=timer)
        cache['only'] = 'value'
        del cache['only']
        self.assertEqual(len(cache), 0)
if __name__ == '__main__':
    unittest.main()
