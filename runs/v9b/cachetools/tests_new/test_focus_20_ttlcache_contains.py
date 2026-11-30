import math
import unittest
from cachetools import TTLCache

class Timer:
    """Mock timer that returns a configurable value."""

    def __init__(self, value=0):
        self._value = value

    def __call__(self):
        return self._value

class TTLCacheContainsTest(unittest.TestCase):
    """Test TTLCache.__contains__ method."""

    def test_key_exists_within_ttl(self):
        """Key should exist when timer is well before expiration."""
        cache = TTLCache(maxsize=10, ttl=100, timer=Timer(0))
        cache['key'] = 'value'
        self.assertIn('key', cache)

    def test_key_missing_returns_false(self):
        """Missing key should return False."""
        cache = TTLCache(maxsize=10, ttl=100, timer=Timer(0))
        self.assertNotIn('nonexistent', cache)

    def test_key_exists_timer_just_before_expiry(self):
        """Key should exist when timer is just before expiration."""
        cache = TTLCache(maxsize=10, ttl=100, timer=Timer(99))
        cache['key'] = 'value'
        self.assertIn('key', cache)

    def test_key_exists_with_zero_ttl(self):
        """Key should not exist when ttl is 0 (expires immediately)."""
        cache = TTLCache(maxsize=10, ttl=0, timer=Timer(0))
        cache['key'] = 'value'
        self.assertNotIn('key', cache)

    def test_key_exists_with_large_ttl(self):
        """Key should exist with very large TTL."""
        cache = TTLCache(maxsize=10, ttl=1000000, timer=Timer(0))
        cache['key'] = 'value'
        self.assertIn('key', cache)

    def test_key_exists_after_access_still_valid(self):
        """Key should still exist after being accessed, within TTL."""
        cache = TTLCache(maxsize=10, ttl=100, timer=Timer(0))
        cache['key'] = 'value'
        _ = cache['key']
        self.assertIn('key', cache)
if __name__ == '__main__':
    unittest.main()
