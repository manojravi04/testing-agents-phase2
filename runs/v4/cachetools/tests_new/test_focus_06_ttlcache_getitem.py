import unittest
from cachetools import TTLCache


class FakeTimer:
    """A fake timer for testing TTLCache."""
    def __init__(self, start_time=0):
        self._time = start_time
    
    def __call__(self):
        return self._time


class TestTTLCacheGetItem(unittest.TestCase):
    def test_getitem_existing_key_not_expired(self):
        """Test that existing keys are returned correctly when not expired."""
        timer = FakeTimer(start_time=0)
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache[1] = 100
        # At time 0, key should be valid (0 <= 10)
        self.assertEqual(cache[1], 100)

    def test_getitem_nonexistent_key(self):
        """Test that non-existent keys raise KeyError without expired logic."""
        timer = FakeTimer(start_time=0)
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        # Key doesn't exist, should raise KeyError from __missing__
        with self.assertRaises(KeyError):
            cache[999]

    def test_getitem_exactly_at_expires_boundary(self):
        """Test that key is not expired when current time equals expires time."""
        timer = FakeTimer(start_time=0)
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache[1] = 100
        # At time 10, exactly at expires: timer() <= link.expires is True
        # So expired = not(True) = False, key should NOT be expired
        timer._time = 10
        self.assertEqual(cache[1], 100)

    def test_getitem_just_past_expires(self):
        """Test that key is expired when current time is just past expires."""
        timer = FakeTimer(start_time=0)
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache[1] = 100
        # At time 11, timer() <= link.expires is False
        # So expired = not(False) = True, key should be expired
        timer._time = 11
        with self.assertRaises(KeyError):
            cache[1]

    def test_getitem_with_zero_ttl(self):
        """Test that keys expire immediately after zero time with zero TTL."""
        timer = FakeTimer(start_time=0)
        cache = TTLCache(maxsize=10, ttl=0, timer=timer)
        cache[1] = 100
        # At time 0: 0 <= 0 is True, so not expired = False, key valid
        self.assertEqual(cache[1], 100)
        # At time 1: 1 <= 0 is False, so not expired = True, key expired
        timer._time = 1
        with self.assertRaises(KeyError):
            cache[1]

    def test_getitem_with_large_ttl(self):
        """Test that keys remain valid with large TTL for extended time."""
        timer = FakeTimer(start_time=0)
        cache = TTLCache(maxsize=10, ttl=1000, timer=timer)
        cache[1] = 100
        # At time 500, still within TTL
        timer._time = 500
        self.assertEqual(cache[1], 100)
        # At time 1001, past TTL
        timer._time = 1001
        with self.assertRaises(KeyError):
            cache[1]

    def test_getitem_multiple_keys_different_times(self):
        """Test multiple keys with same TTL at different times."""
        timer = FakeTimer(start_time=0)
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache[1] = 100
        cache[2] = 200
        cache[3] = 300
        
        # At time 5, all keys should be valid
        timer._time = 5
        self.assertEqual(cache[1], 100)
        self.assertEqual(cache[2], 200)
        self.assertEqual(cache[3], 300)
        
        # At time 11, all keys should be expired
        timer._time = 11
        with self.assertRaises(KeyError):
            cache[1]
        with self.assertRaises(KeyError):
            cache[2]
        with self.assertRaises(KeyError):
            cache[3]


if __name__ == '__main__':
    unittest.main()