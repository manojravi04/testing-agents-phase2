import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing."""

    def __init__(self, start_time=0):
        self.current_time = start_time

    def __call__(self):
        return self.current_time

class TLRUCacheExpireTest(unittest.TestCase):

    def test_expire_with_custom_time_value(self):
        """Test that expire accepts custom time parameter (line 594)."""
        timer = FakeTimer()
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 1, timer=timer)
        cache[1] = 1
        expired = cache.expire(time=100)
        self.assertEqual(1, len(expired))

    def test_expire_empty_cache(self):
        """Test expire with empty cache."""
        timer = FakeTimer()
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 1, timer=timer)
        expired = cache.expire()
        self.assertEqual(0, len(expired))

    def test_expire_at_expiration_boundary(self):
        """Test expire exactly at expiration time (boundary test)."""
        timer = FakeTimer()
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 10, timer=timer)
        cache[1] = 1
        expired = cache.expire(time=10)
        self.assertEqual(0, len(expired))
        self.assertEqual(1, len(cache))

    def test_expire_just_past_expiration(self):
        """Test expire just past expiration time."""
        timer = FakeTimer()
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 10, timer=timer)
        cache[1] = 1
        expired = cache.expire(time=11)
        self.assertEqual(1, len(expired))
        self.assertEqual(0, len(cache))
