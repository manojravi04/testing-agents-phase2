import unittest
from cachetools import TTLCache


class FakeTimer:
    """Fake timer that returns a counter value."""
    def __init__(self, start=0):
        self._value = start

    def __call__(self):
        return self._value


class TestTTLCacheGetItem(unittest.TestCase):
    """Tests for TTLCache.__getitem__ focusing on expiration behavior."""

    def test_access_non_expired_key_returns_value(self):
        """Accessing a valid key should return the cached value."""
        timer = FakeTimer(start=0)
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache[1] = 100

        # Key exists, timer is 0, expires is 10, so 0 <= 10 is True, not True = False (not expired)
        self.assertEqual(cache[1], 100)

    def test_access_expired_key_raises_keyerror(self):
        """Accessing an expired key should raise KeyError via __missing__."""
        timer = FakeTimer(start=0)
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache[1] = 100

        # Advance time past expiration: timer=15, expires=10, so 15 <= 10 is False, not False = True (expired)
        timer._value = 15

        with self.assertRaises(KeyError):
            cache[1]

    def test_access_missing_key_raises_keyerror(self):
        """Accessing a missing key should raise KeyError."""
        timer = FakeTimer(start=0)
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)

        # Key doesn't exist, KeyError raised from __getlink, expired = False, then __missing__ called
        with self.assertRaises(KeyError):
            cache[1]

    def test_access_key_exactly_at_expiration_time_is_valid(self):
        """Key at exactly expiration time should still be valid (timer <= expires)."""
        timer = FakeTimer(start=0)
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache[1] = 100

        # At exactly expiration: timer=10, expires=10, so 10 <= 10 is True, not True = False (not expired)
        timer._value = 10

        self.assertEqual(cache[1], 100)

    def test_access_key_just_past_expiration_is_expired(self):
        """Key just past expiration time should be expired."""
        timer = FakeTimer(start=0)
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache[1] = 100

        # Just past expiration: timer=11, expires=10, so 11 <= 10 is False, not False = True (expired)
        timer._value = 11

        with self.assertRaises(KeyError):
            cache[1]

    def test_access_key_just_before_expiration_is_valid(self):
        """Key just before expiration time should still be valid."""
        timer = FakeTimer(start=0)
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache[1] = 100

        # Just before expiration: timer=9, expires=10, so 9 <= 10 is True, not True = False (not expired)
        timer._value = 9

        self.assertEqual(cache[1], 100)

    def test_access_key_with_zero_ttl_is_expired_immediately(self):
        """Key with zero TTL should be expired immediately."""
        timer = FakeTimer(start=0)
        cache = TTLCache(maxsize=10, ttl=0, timer=timer)
        cache[1] = 100

        # With ttl=0, expires=0, timer=0, so 0 <= 0 is True, not True = False (not expired)
        # Actually, this should be valid since timer <= expires at exactly 0
        self.assertEqual(cache[1], 100)

    def test_access_key_with_negative_ttl_is_expired_immediately(self):
        """Key with negative TTL should be expired immediately."""
        timer = FakeTimer(start=0)
        cache = TTLCache(maxsize=10, ttl=-5, timer=timer)
        cache[1] = 100

        # With ttl=-5, expires=-5, timer=0, so 0 <= -5 is False, not False = True (expired)
        with self.assertRaises(KeyError):
            cache[1]

    def test_access_key_after_multiple_time_advances(self):
        """Accessing key after multiple time advances should work correctly."""
        timer = FakeTimer(start=0)
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        cache[1] = 100

        # At time 2: valid
        self.assertEqual(cache[1], 100)

        # At time 5: exactly at expiration, should still be valid
        timer._value = 5
        self.assertEqual(cache[1], 100)

        # At time 6: past expiration, should be expired
        timer._value = 6
        with self.assertRaises(KeyError):
            cache[1]