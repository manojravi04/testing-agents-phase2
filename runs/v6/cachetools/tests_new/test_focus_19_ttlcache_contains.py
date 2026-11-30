import unittest
from cachetools import TTLCache

class FakeTimer:
    """Fake timer that returns a fixed value."""

    def __init__(self, value=0):
        self.value = value

    def __call__(self):
        return self.value

class TestTTLCacheContains(unittest.TestCase):
    """Tests for TTLCache.__contains__ method."""

    def test_contains_key_not_expired(self):
        """Key exists and is not expired - should return True."""
        cache = TTLCache(maxsize=10, ttl=100, timer=FakeTimer(0))
        cache[1] = 'value'
        self.assertIn(1, cache)

    def test_contains_key_missing(self):
        """Key doesn't exist - should return False."""
        cache = TTLCache(maxsize=10, ttl=100, timer=FakeTimer())
        self.assertNotIn(999, cache)

    def test_contains_just_before_expiry(self):
        """Key exists and timer is just before expiry - should return True."""
        cache = TTLCache(maxsize=10, ttl=100, timer=FakeTimer(10))
        cache[1] = 'value'
        self.assertIn(1, cache)

    def test_contains_multiple_items_some_expired(self):
        """Multiple items with different expiry states."""
        cache = TTLCache(maxsize=10, ttl=10, timer=FakeTimer(5))
        cache[1] = 'value1'
        cache[2] = 'value2'
        cache[3] = 'value3'
        self.assertIn(1, cache)
        self.assertIn(2, cache)
        self.assertIn(3, cache)
        cache._TTLCache__links[1].expires = 5
        self.assertNotIn(1, cache)
        self.assertIn(2, cache)
        self.assertIn(3, cache)

    def test_contains_empty_cache(self):
        """Empty cache - should return False for any key."""
        cache = TTLCache(maxsize=10, ttl=100, timer=FakeTimer())
        self.assertNotIn(1, cache)
        self.assertNotIn('key', cache)
        self.assertNotIn(0, cache)
if __name__ == '__main__':
    unittest.main()
