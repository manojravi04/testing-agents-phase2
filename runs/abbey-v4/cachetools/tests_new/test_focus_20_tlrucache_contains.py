import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer that returns a specific time value."""

    def __init__(self, value=0):
        self._value = value

    def __call__(self):
        return self._value

class TLRUCacheContainsTest(unittest.TestCase):
    """Test TLRUCache.__contains__ method."""

    def test_key_not_in_cache_returns_false(self):
        """Key not in cache should return False."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=FakeTimer(0))
        self.assertFalse(1 in cache)
        self.assertFalse(2 in cache)

    def test_key_in_cache_not_expired_returns_true(self):
        """Key in cache and not expired should return True."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=FakeTimer(0))
        cache[1] = 1
        self.assertTrue(1 in cache)

    def test_multiple_keys_with_different_expiration(self):
        """Test multiple keys with different expiration times."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 5, timer=FakeTimer(0))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        self.assertTrue(1 in cache)
        self.assertTrue(2 in cache)
        self.assertTrue(3 in cache)
        cache._FakeTimer__wrapped_timer._value = 6
        self.assertFalse(1 in cache)
        self.assertFalse(2 in cache)
        self.assertFalse(3 in cache)

    def test_empty_cache_contains_returns_false(self):
        """Empty cache should return False for any key."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=FakeTimer(0))
        self.assertFalse(1 in cache)
        self.assertFalse(2 in cache)
        self.assertFalse(3 in cache)
if __name__ == '__main__':
    unittest.main()
