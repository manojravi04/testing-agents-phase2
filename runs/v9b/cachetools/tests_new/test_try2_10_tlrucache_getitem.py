"""Tests for TLRUCache.__getitem__ focusing on unchecked lines."""
import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer that returns a fixed value."""

    def __init__(self, value=0):
        self._value = value

    def __call__(self):
        return self._value

class TestTLRUCacheGetItem(unittest.TestCase):
    """Test TLRUCache.__getitem__ with fake timer."""

    def test_ttu_zero_immediate_expiry(self):
        """Test with ttu returning 0, meaning items expire immediately.
        
        Items with ttu=0 should expire at the moment of creation.
        Any access after creation should fail.
        """
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 0, timer=FakeTimer(0))
        cache[1] = 'value1'
        with self.assertRaises(KeyError):
            cache[1]

    def test_ttu_large_value_never_expires_in_test(self):
        """Test with very large ttu, items practically never expire during test.
        
        With ttu returning a large value, items should remain valid throughout test.
        """
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 1000000, timer=FakeTimer(0))
        cache[1] = 'value1'
        self.assertEqual('value1', cache[1])
        cache._value = 500000
        self.assertEqual('value1', cache[1])

    def test_cache_state_after_successful_access(self):
        """Test that cache state is correct after accessing valid keys.
        
        After accessing a valid key, the key should still be in the cache.
        The cache should contain the expected number of items.
        """
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=FakeTimer(0))
        cache[1] = 'a'
        cache[2] = 'b'
        cache[3] = 'c'
        self.assertEqual('b', cache[2])
        self.assertEqual(3, len(cache))
        self.assertIn(1, cache)
        self.assertIn(2, cache)
        self.assertIn(3, cache)

    def test_timer_just_before_expiry_is_valid(self):
        """Test timer value just before expiry.
        
        When timer is less than expires, the item should be valid.
        """
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 25, timer=FakeTimer(0))
        cache[1] = 'value1'
        cache._value = 24
        self.assertEqual('value1', cache[1])
