import math
import unittest
from cachetools import TTLCache

class Timer:
    """Fake timer that returns a fixed value."""

    def __init__(self, value=0):
        self.value = value

    def __call__(self):
        return self.value

class TimerIncrement:
    """Fake timer that returns an incrementing value."""

    def __init__(self, start=0):
        self.value = start

    def __call__(self):
        result = self.value
        self.value += 1
        return result

class TTLCacheGetItemTest(unittest.TestCase):
    """Tests for TTLCache.__getitem__ focusing on expiration boundary conditions."""

    def test_valid_key_returns_value(self):
        """A valid, non-expired key should return the cached value."""
        cache = TTLCache(maxsize=10, ttl=100, timer=Timer(value=0))
        cache[1] = 100
        self.assertEqual(cache[1], 100)

    def test_expired_key_raises_keyerror(self):
        """An expired key should raise KeyError."""
        cache = TTLCache(maxsize=10, ttl=1, timer=TimerIncrement(start=0))
        cache[1] = 100
        with self.assertRaises(KeyError):
            cache[1]

    def test_key_exactly_at_expiry_is_not_expired(self):
        """A key with timer equal to expires should not be expired (boundary test)."""
        cache = TTLCache(maxsize=10, ttl=5, timer=Timer(value=5))
        cache[1] = 100
        self.assertEqual(cache[1], 100)

    def test_key_before_expiry_is_valid(self):
        """A key with timer before expires should be valid."""
        cache = TTLCache(maxsize=10, ttl=5, timer=Timer(value=3))
        cache[1] = 100
        self.assertEqual(cache[1], 100)

    def test_missing_key_raises_keyerror(self):
        """A missing key should raise KeyError."""
        cache = TTLCache(maxsize=10, ttl=100, timer=Timer(value=0))
        with self.assertRaises(KeyError):
            cache[999]
