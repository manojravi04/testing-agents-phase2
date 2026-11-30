import unittest
from cachetools import TTLCache

class FakeTimer:

    def __init__(self, start_time=0):
        self.current = start_time
        self.start_time = start_time

    def __call__(self):
        return self.current

class TTLCacheGetItemTest(unittest.TestCase):

    def test_key_not_expired_returns_cached_value(self):
        """Test that non-expired keys return cached value."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=100, timer=timer)
        cache[1] = 100
        result = cache[1]
        self.assertEqual(result, 100)

    def test_key_expires_just_after_ttl_is_expired(self):
        """Test that key expires when timer passes expires time."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        cache[1] = 100
        timer.current = 0
        result = cache[1]
        self.assertEqual(result, 100)
        timer.current = 6
        with self.assertRaises(KeyError):
            cache[1]

    def test_key_expires_just_before_ttl_is_expired(self):
        """Test that key expires just before TTL boundary."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        cache[1] = 100
        timer.current = 4.999
        result = cache[1]
        self.assertEqual(result, 100)
        timer.current = 5.001
        with self.assertRaises(KeyError):
            cache[1]

    def test_missing_key_after_addition(self):
        """Test missing key behavior after adding and removing."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=100, timer=timer)
        cache[1] = 100
        del cache[1]
        with self.assertRaises(KeyError):
            cache[1]

    def test_multiple_keys_with_different_expirations(self):
        """Test multiple keys with different TTL values."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache[1] = 100
        cache[2] = 200
        timer.current = 0
        self.assertEqual(cache[1], 100)
        self.assertEqual(cache[2], 200)
        timer.current = 11
        with self.assertRaises(KeyError):
            cache[1]
        with self.assertRaises(KeyError):
            cache[2]

    def test_accessing_non_expired_key_does_not_expire_it(self):
        """Test that accessing a valid key doesn't cause it to be expired."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        cache[1] = 100
        timer.current = 0
        self.assertEqual(cache[1], 100)
        timer.current = 5
        self.assertEqual(cache[1], 100)

    def test_key_expires_before_access(self):
        """Test key that expires before it's accessed."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=2, timer=timer)
        cache[1] = 100
        timer.current = 3
        with self.assertRaises(KeyError):
            cache[1]
if __name__ == '__main__':
    unittest.main()
