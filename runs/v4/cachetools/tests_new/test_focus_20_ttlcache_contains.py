import unittest
import math
from cachetools import TTLCache

class Timer:
    """Fake timer that returns a counter value."""

    def __init__(self, start=0):
        self._time = start

    def __call__(self):
        return self._time

    def advance(self, delta):
        self._time += delta

class TTLCacheContainsTest(unittest.TestCase):

    def test_key_not_in_cache(self):
        """Key that was never added should return False."""
        cache = TTLCache(maxsize=10, ttl=5, timer=Timer())
        self.assertFalse(cache[1])

    def test_key_in_cache_not_expired(self):
        """Key in cache that hasn't expired should return True."""
        cache = TTLCache(maxsize=10, ttl=5, timer=Timer())
        cache[1] = 'value'
        self.assertTrue(cache[1])

    def test_boundary_exactly_at_expiry(self):
        """Key at exactly expiry time should return False (timer < expires, not <=)."""
        cache = TTLCache(maxsize=10, ttl=5, timer=Timer())
        cache[1] = 'value'
        cache._Timer__time = 5
        self.assertFalse(cache[1])

    def test_just_before_expiry(self):
        """Key just before expiry should return True."""
        cache = TTLCache(maxsize=10, ttl=5, timer=Timer())
        cache[1] = 'value'
        cache._Timer__time = 4.9
        self.assertTrue(cache[1])

    def test_multiple_keys_mixed_expiry(self):
        """Multiple keys with different expiry states."""
        cache = TTLCache(maxsize=10, ttl=5, timer=Timer())
        cache[1] = 'value1'
        cache[2] = 'value2'
        cache[3] = 'value3'
        self.assertTrue(cache[1])
        self.assertTrue(cache[2])
        self.assertTrue(cache[3])
        cache._Timer__time = 5
        self.assertFalse(cache[1])
        self.assertFalse(cache[2])
        self.assertFalse(cache[3])

    def test_key_after_addition_not_expired(self):
        """Key added, then checked immediately should be valid."""
        cache = TTLCache(maxsize=10, ttl=5, timer=Timer(start=0))
        cache[1] = 'value'
        self.assertTrue(cache[1])

    def test_key_after_time_advance_within_ttl(self):
        """Key added, time advances but still within TTL."""
        cache = TTLCache(maxsize=10, ttl=10, timer=Timer(start=0))
        cache[1] = 'value'
        cache._Timer__time = 5
        self.assertTrue(cache[1])

    def test_key_after_time_advance_at_boundary(self):
        """Key added, time advances to exactly TTL boundary."""
        cache = TTLCache(maxsize=10, ttl=10, timer=Timer(start=0))
        cache[1] = 'value'
        cache._Timer__time = 10
        self.assertFalse(cache[1])
if __name__ == '__main__':
    unittest.main()
