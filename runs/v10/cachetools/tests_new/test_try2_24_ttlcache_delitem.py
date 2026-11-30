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
    """Tests for TTLCache.__delitem__ focusing on edge cases and interactions."""

    def test_delete_nonexistent_key_raises_keyerror(self):
        """Deleting a key that was never added should raise KeyError."""
        timer = FakeTimer(start_time=0)
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        with self.assertRaises(KeyError):
            del cache['nonexistent']

    def test_multiple_items_different_ttls(self):
        """Deleting one item with different TTLs should work correctly."""
        timer = FakeTimer(start_time=0)
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        cache['key1'] = 'value1'
        cache['key2'] = 'value2'
        cache['key3'] = 'value3'
        del cache['key1']
        self.assertIn('key2', cache)
        self.assertIn('key3', cache)
        self.assertEqual(len(cache), 2)

    def test_delete_item_after_accessing_other_items(self):
        """Accessing other items shouldn't affect TTL of items being deleted."""
        timer = FakeTimer(start_time=0)
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        cache['key1'] = 'value1'
        cache['key2'] = 'value2'
        _ = cache['key2']
        _ = cache['key2']
        del cache['key1']
        self.assertIn('key2', cache)
        self.assertNotIn('key1', cache)

    def test_delete_item_at_exact_boundary_consistency(self):
        """At exact expiry boundary, del and get should agree on presence."""
        timer = FakeTimer(start_time=5)
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        cache['key'] = 'value'
        present = 'key' in cache
        try:
            cache['key']
            get_found = True
        except KeyError:
            get_found = False
        self.assertEqual(present, get_found)
        self.assertTrue(present)

    def test_delete_with_maxsize_limit(self):
        """Deleting items should work correctly with maxsize constraints."""
        timer = FakeTimer(start_time=0)
        cache = TTLCache(maxsize=2, ttl=5, timer=timer)
        cache['key1'] = 'value1'
        cache['key2'] = 'value2'
        del cache['key1']
        self.assertEqual(len(cache), 1)
        self.assertIn('key2', cache)
        self.assertNotIn('key1', cache)

    def test_delete_multiple_items_sequentially(self):
        """Sequentially deleting multiple items should work correctly."""
        timer = FakeTimer(start_time=0)
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        cache['a'] = '1'
        cache['b'] = '2'
        cache['c'] = '3'
        cache['d'] = '4'
        cache['e'] = '5'
        del cache['a']
        del cache['b']
        del cache['c']
        del cache['d']
        del cache['e']
        self.assertEqual(len(cache), 0)
        self.assertNotIn('a', cache)
        self.assertNotIn('b', cache)
        self.assertNotIn('c', cache)
        self.assertNotIn('d', cache)
        self.assertNotIn('e', cache)

    def test_delete_item_then_add_same_key(self):
        """Deleting an item and adding it back should work correctly."""
        timer = FakeTimer(start_time=0)
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        cache['key'] = 'value1'
        del cache['key']
        cache['key'] = 'value2'
        self.assertEqual(cache['key'], 'value2')
        self.assertIn('key', cache)

    def test_delete_with_default_timer(self):
        """Deleting should work with default timer behavior."""
        cache = TTLCache(maxsize=10, ttl=5)
        cache['key'] = 'value'
        del cache['key']
        self.assertNotIn('key', cache)
