import unittest
from cachetools import TTLCache


class FakeTimer:
    """A fake timer for testing."""
    def __init__(self, start_time=0):
        self._time = start_time
    
    def __call__(self):
        return self._time


class TTLCacheContainsTest(unittest.TestCase):
    def test_nonexistent_key_returns_false(self):
        """Test that __contains__ returns False for keys that don't exist."""
        # Create cache and check for key that was never added
        cache = TTLCache(maxsize=10, ttl=1, timer=FakeTimer())
        # Key 999 was never added to cache
        self.assertFalse(999 in cache)

    def test_existing_key_within_ttl_returns_true(self):
        """Test that __contains__ returns True for existing key before TTL expires."""
        # Create cache with ttl=1, timer starts at 0
        cache = TTLCache(maxsize=10, ttl=1, timer=FakeTimer())
        # Add key 1 with value 100
        cache[1] = 100
        # Timer is at 0, which is < expires (0 + 1 = 1), so key should be in cache
        self.assertTrue(1 in cache)

    def test_key_expired_at_exactly_ttl_returns_false(self):
        """Test that __contains__ returns False when timer equals expires exactly."""
        # Create cache with ttl=1, timer starts at 0
        cache = TTLCache(maxsize=10, ttl=1, timer=FakeTimer())
        # Add key 1
        cache[1] = 1
        # Advance timer to exactly 1 (expires = 0 + 1 = 1)
        # Since timer() < link.expires is 1 < 1 = False, key should not be in cache
        cache._FakeTimer__time = 1
        self.assertFalse(1 in cache)

    def test_key_expired_just_past_ttl_returns_false(self):
        """Test that __contains__ returns False when timer is just past TTL."""
        # Create cache with ttl=1, timer starts at 0
        cache = TTLCache(maxsize=10, ttl=1, timer=FakeTimer())
        # Add key 1
        cache[1] = 1
        # Advance timer to 1.000001 (past expires = 1)
        # Since timer() < link.expires is 1.000001 < 1 = False, key should not be in cache
        cache._FakeTimer__time = 1.000001
        self.assertFalse(1 in cache)

    def test_multiple_keys_with_different_expiration(self):
        """Test __contains__ with multiple keys at different expiration states."""
        # Create cache with ttl=2, timer starts at 0
        cache = TTLCache(maxsize=10, ttl=2, timer=FakeTimer())
        # Add keys 1, 2, 3
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        # All keys should be in cache at time 0
        self.assertTrue(1 in cache)
        self.assertTrue(2 in cache)
        self.assertTrue(3 in cache)
        # Advance timer to 2 (exactly at TTL)
        cache._FakeTimer__time = 2
        # All keys should be expired (timer < expires is 2 < 2 = False)
        self.assertFalse(1 in cache)
        self.assertFalse(2 in cache)
        self.assertFalse(3 in cache)

    def test_key_added_after_expiration(self):
        """Test that new key can be added after previous keys expired."""
        # Create cache with maxsize=2, ttl=1, timer starts at 0
        cache = TTLCache(maxsize=2, ttl=1, timer=FakeTimer())
        # Add two keys
        cache[1] = 1
        cache[2] = 2
        # Advance timer to 1 (both keys expire)
        cache._FakeTimer__time = 1
        # Both keys should be expired
        self.assertFalse(1 in cache)
        self.assertFalse(2 in cache)
        # Add a new key
        cache[3] = 3
        # New key should be in cache at time 1
        self.assertTrue(3 in cache)

    def test_key_reaccessed_does_not_affect_expiration(self):
        """Test that accessing a key doesn't change its expiration."""
        # Create cache with ttl=1, timer starts at 0
        cache = TTLCache(maxsize=10, ttl=1, timer=FakeTimer())
        # Add key 1
        cache[1] = 1
        # Access key 1 (should still be in cache)
        self.assertTrue(1 in cache)
        # Advance timer to 0.5 (still within TTL)
        cache._FakeTimer__time = 0.5
        # Key should still be in cache
        self.assertTrue(1 in cache)
        # Advance timer to 1 (exactly at TTL)
        cache._FakeTimer__time = 1
        # Key should be expired
        self.assertFalse(1 in cache)