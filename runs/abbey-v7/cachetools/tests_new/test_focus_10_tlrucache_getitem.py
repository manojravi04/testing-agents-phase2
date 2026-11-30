import unittest
import math
from unittest import mock
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing."""

    def __init__(self, start_time=0):
        self._time = start_time

    def __call__(self):
        return self._time

    def advance(self, delta=1):
        self._time += delta

class TLRUCacheGetItemTest(unittest.TestCase):

    def setUp(self):
        self.timer = FakeTimer()
        self.cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 10, timer=self.timer)

    def test_exactly_at_expiry_boundary_is_not_expired(self):
        """Test that timer() <= expires means not expired at exact boundary."""
        self.cache[1] = 100
        self.timer.advance(5)
        result = self.cache[1]
        self.assertEqual(100, result)

    def test_just_past_expiry_is_expired(self):
        """Test that timer() > expires means expired just past boundary."""
        self.cache[1] = 100
        self.timer.advance(6)
        with self.assertRaises(KeyError):
            self.cache[1]

    def test_timer_very_past_expiry(self):
        """Test item expired when timer is far past expiry."""
        self.cache[1] = 100
        self.timer.advance(100)
        with self.assertRaises(KeyError):
            self.cache[1]

    def test_item_access_does_not_expire(self):
        """Test that accessing valid item does not change expiry."""
        self.cache[1] = 100
        result = self.cache[1]
        self.assertEqual(100, result)
        self.timer.advance(50)
        result = self.cache[1]
        self.assertEqual(100, result)

    def test_new_item_after_expired_item(self):
        """Test that adding new item after expired item works."""
        self.cache[1] = 100
        self.timer.advance(6)
        self.cache[2] = 200
        self.assertEqual(200, self.cache[2])
        with self.assertRaises(KeyError):
            self.cache[1]

    def test_many_items_access_order(self):
        """Test that accessing valid items works with multiple items."""
        self.cache[1] = 1
        self.cache[2] = 2
        self.cache[3] = 3
        self.cache[4] = 4
        self.cache[5] = 5
        for i in range(1, 6):
            self.assertEqual(i, self.cache[i])
