import unittest
from cachetools import TTLCache

class ControllableTimer:
    """Timer with controllable time value for testing."""

    def __init__(self, start_time=0):
        self._time = start_time

    def __call__(self):
        return self._time

    def set_time(self, time_value):
        self._time = time_value

class TestTTLCacheDelitem(unittest.TestCase):

    def test_delete_item_just_past_expiry(self):
        """Deleting an item just past expiry time should raise KeyError."""
        timer = ControllableTimer(start_time=0)
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache['key1'] = 'value1'
        timer.set_time(10.01)
        with self.assertRaises(KeyError):
            del cache['key1']
        self.assertNotIn('key1', cache)

    def test_delete_item_past_expiry(self):
        """Deleting an item past expiry time should raise KeyError."""
        timer = ControllableTimer(start_time=0)
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache['key1'] = 'value1'
        timer.set_time(11)
        with self.assertRaises(KeyError):
            del cache['key1']
        self.assertNotIn('key1', cache)

    def test_delete_item_with_negative_ttl(self):
        """Deleting an item with negative TTL should raise KeyError."""
        timer = ControllableTimer(start_time=0)
        cache = TTLCache(maxsize=10, ttl=-5, timer=timer)
        cache['key1'] = 'value1'
        with self.assertRaises(KeyError):
            del cache['key1']
        self.assertNotIn('key1', cache)

    def test_delete_nonexistent_key(self):
        """Deleting a non-existent key should raise KeyError."""
        timer = ControllableTimer(start_time=0)
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        with self.assertRaises(KeyError):
            del cache['key1']
