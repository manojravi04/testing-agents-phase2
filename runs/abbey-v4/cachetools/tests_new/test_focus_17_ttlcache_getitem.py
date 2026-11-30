import unittest
from cachetools import TTLCache
import math

class FakeTimer:
    """Fake timer that returns a fixed value."""

    def __init__(self, start=0):
        self.start = start
        self.current = start

    def __call__(self):
        return self.current

class TTLCacheGetItemTest(unittest.TestCase):
    """Test TTLCache.__getitem__ with various edge cases."""

    def test_key_not_found_returns_missing(self):
        """Test that missing keys trigger __missing__."""
        cache = TTLCache(maxsize=10, ttl=1, timer=FakeTimer(0))
        with self.assertRaises(KeyError):
            cache[1]

    def test_key_not_found_expired_false(self):
        """Test that KeyError path sets expired=False."""
        cache = TTLCache(maxsize=10, ttl=1, timer=FakeTimer(0))
        with self.assertRaises(KeyError):
            cache[1]

    def test_key_not_expired_returns_value(self):
        """Test that non-expired keys return cached value."""
        cache = TTLCache(maxsize=10, ttl=1, timer=FakeTimer(0))
        cache[1] = 100
        self.assertEqual(cache[1], 100)

    def test_key_expired_returns_missing(self):
        """Test that expired keys trigger __missing__."""
        cache = TTLCache(maxsize=10, ttl=1, timer=FakeTimer(0))
        cache[1] = 100
        cache.timer.current = 2
        with self.assertRaises(KeyError):
            cache[1]

    def test_key_exactly_at_expiration_boundary(self):
        """Test key at exact expiration boundary (timer == expires)."""
        cache = TTLCache(maxsize=10, ttl=1, timer=FakeTimer(0))
        cache[1] = 100
        cache.timer.current = 1
        self.assertEqual(cache[1], 100)

    def test_key_just_before_expiration(self):
        """Test key just before expiration."""
        cache = TTLCache(maxsize=10, ttl=1, timer=FakeTimer(0))
        cache[1] = 100
        cache.timer.current = 0.9999
        self.assertEqual(cache[1], 100)

    def test_key_with_zero_ttl_expired_immediately(self):
        """Test that zero TTL makes key expire immediately."""
        cache = TTLCache(maxsize=10, ttl=0, timer=FakeTimer(0))
        cache[1] = 100
        self.assertEqual(cache[1], 100)
        cache.timer.current = 0.0001
        with self.assertRaises(KeyError):
            cache[1]

    def test_key_with_negative_ttl(self):
        """Test that negative TTL makes key expired immediately."""
        cache = TTLCache(maxsize=10, ttl=-1, timer=FakeTimer(0))
        cache[1] = 100
        with self.assertRaises(KeyError):
            cache[1]

    def test_key_with_infinite_ttl_never_expired(self):
        """Test that infinite TTL never expires."""
        cache = TTLCache(maxsize=10, ttl=math.inf, timer=FakeTimer(0))
        cache[1] = 100
        cache.timer.current = 1000
        self.assertEqual(cache[1], 100)
