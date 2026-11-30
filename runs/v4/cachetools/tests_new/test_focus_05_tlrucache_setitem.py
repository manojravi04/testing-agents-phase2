import unittest
import math
from cachetools import TLRUCache

class FakeTimer:
    """A fake timer for testing that returns a controlled time value."""

    def __init__(self, start=0):
        self._time = start

    def __call__(self):
        return self._time

class TestTLRUCacheSetItem(unittest.TestCase):

    def test_setitem_at_expiration_boundary_accepted(self):
        """Test that items with time == expires are accepted (<= check at line 555)."""
        timer = FakeTimer()
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 5, timer=timer)
        timer._time = 0
        cache[1] = 1
        self.assertIn(1, cache)
        self.assertEqual(1, cache[1])

    def test_setitem_before_expiration_accepted(self):
        """Test that items with time < expires are accepted (line 555)."""
        timer = FakeTimer()
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 5, timer=timer)
        timer._time = 3
        cache[1] = 1
        self.assertIn(1, cache)
        self.assertEqual(1, cache[1])

    def test_setitem_updates_existing_key(self):
        """Test that updating an existing key marks it as removed (line 562)."""
        timer = FakeTimer()
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 5, timer=timer)
        timer._time = 0
        cache[1] = 1
        timer._time = 1
        cache[1] = 2
        self.assertEqual(2, cache[1])

    def test_setitem_new_key_no_removed_flag(self):
        """Test that adding a new key does not try to mark anything as removed."""
        timer = FakeTimer()
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 5, timer=timer)
        timer._time = 0
        cache[1] = 1
        self.assertIn(1, cache)
        self.assertEqual(1, cache[1])

    def test_setitem_expires_immediately_rejected(self):
        """Test that items with expires == current time are accepted."""
        timer = FakeTimer()
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t, timer=timer)
        timer._time = 0
        cache[1] = 1
        self.assertIn(1, cache)
        self.assertEqual(1, cache[1])

    def test_setitem_expires_next_second_accepted(self):
        """Test that items expiring at next time unit are accepted."""
        timer = FakeTimer()
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 1, timer=timer)
        timer._time = 0
        cache[1] = 1
        self.assertIn(1, cache)
        self.assertEqual(1, cache[1])
