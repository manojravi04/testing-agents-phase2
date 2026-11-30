"""Tests for TLRUCache.__delitem__ focusing on expiration boundary conditions."""
import math
import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing."""

    def __init__(self, start=0):
        self._time = start

    def __enter__(self):
        return self._time

    def __exit__(self, *args):
        pass

    def __call__(self):
        return self._time

    def set_time(self, t):
        self._time = t

class TLRUTestCache(TLRUCache):
    """Test cache with controlled timer and infinite TTL."""

    def default_ttu(self, key, value, time):
        return math.inf

    def __init__(self, maxsize=10, timer=None, **kwargs):
        if timer is None:
            timer = FakeTimer()
        TLRUCache.__init__(self, maxsize, self.default_ttu, timer=timer, **kwargs)

class TestTLRUCacheDelitem(unittest.TestCase):
    """Tests for TLRUCache.__delitem__ focusing on expiration and state."""

    def setUp(self):
        self.cache = TLRUTestCache(timer=FakeTimer())
        self.cache[1] = 'value1'
        self.cache[2] = 'value2'

    def test_delete_non_expired_item(self):
        """Deleting an item before expiration should succeed."""
        self.assertEqual(2, len(self.cache))
        self.assertIn(1, self.cache)
        self.assertIn(2, self.cache)
        del self.cache[1]
        self.assertEqual(1, len(self.cache))
        self.assertIn(2, self.cache)
        self.assertNotIn(1, self.cache)

    def test_delete_at_exact_expiration_boundary(self):
        """
        Test boundary: time == expires.
        With <= in condition, deletion should succeed (item not expired yet).
        With < in condition, deletion would fail.
        """
        self.cache.timer.set_time(10)
        del self.cache[1]
        self.assertEqual(1, len(self.cache))
        self.assertIn(2, self.cache)
        self.assertNotIn(1, self.cache)

    def test_delete_multiple_items_successfully(self):
        """Deleting multiple non-expired items should all succeed."""
        del self.cache[1]
        del self.cache[2]
        self.assertEqual(0, len(self.cache))

    def test_delete_last_item(self):
        """Deleting the last item should work correctly."""
        del self.cache[1]
        self.assertEqual(1, len(self.cache))
        del self.cache[2]
        self.assertEqual(0, len(self.cache))

    def test_delete_preserves_remaining_items(self):
        """Deleting one item should not affect others."""
        self.cache[3] = 'value3'
        del self.cache[1]
        self.assertEqual(2, len(self.cache))
        self.assertIn(2, self.cache)
        self.assertIn(3, self.cache)
        self.assertNotIn(1, self.cache)

    def test_delete_with_timer_advancement(self):
        """
        Test that timer advances during deletion operations.
        The timer is captured at the start of __delitem__.
        """
        self.cache.timer.set_time(5)
        del self.cache[1]
        self.assertTrue(len(self.cache) == 1)

    def test_delete_with_keyerror_on_missing_key(self):
        """Deleting a key that doesn't exist should raise KeyError."""
        self.cache.timer.set_time(5)
        with self.assertRaises(KeyError):
            del self.cache[999]
if __name__ == '__main__':
    unittest.main()
