import unittest
from cachetools import TTLCache

class FakeTimer:
    """Fake timer that returns a fixed time value."""

    def __init__(self, time_value=0):
        self.time_value = time_value

    def __call__(self):
        return self.time_value

class TestTTLCacheExpire(unittest.TestCase):

    def test_expire_empty_cache(self):
        """Test expire on empty cache returns empty list."""
        cache = TTLCache(maxsize=10, ttl=100, timer=FakeTimer())
        expired = cache.expire()
        self.assertEqual(expired, [])

    def test_expire_no_expired_items(self):
        """Test expire returns empty list when no items are expired."""
        cache = TTLCache(maxsize=10, ttl=100, timer=FakeTimer())
        cache[1] = 'a'
        cache[2] = 'b'
        expired = cache.expire()
        self.assertEqual(expired, [])
        self.assertEqual(len(cache), 2)
        self.assertIn(1, cache)
        self.assertIn(2, cache)

    def test_expire_all_items_expired(self):
        """Test expire removes all expired items."""
        timer = FakeTimer(time_value=0)
        cache = TTLCache(maxsize=10, ttl=100, timer=timer)
        cache[1] = 'a'
        cache[2] = 'b'
        expired = cache.expire(time=200)
        self.assertEqual(expired, [(1, 'a'), (2, 'b')])
        self.assertEqual(len(cache), 0)

    def test_expire_boundary_exact_ttl(self):
        """Test expire behavior at exact TTL boundary (time == expires)."""
        timer = FakeTimer(time_value=0)
        cache = TTLCache(maxsize=10, ttl=100, timer=timer)
        cache[1] = 'a'
        expired = cache.expire(time=100)
        self.assertEqual(expired, [(1, 'a')])
        self.assertNotIn(1, cache)

    def test_expire_boundary_just_before_ttl(self):
        """Test expire behavior just before TTL expires (time < expires)."""
        timer = FakeTimer(time_value=0)
        cache = TTLCache(maxsize=10, ttl=100, timer=timer)
        cache[1] = 'a'
        expired = cache.expire(time=99)
        self.assertEqual(expired, [])
        self.assertIn(1, cache)

    def test_expire_with_explicit_time(self):
        """Test expire with explicit time parameter."""
        timer = FakeTimer(time_value=0)
        cache = TTLCache(maxsize=10, ttl=100, timer=timer)
        cache[1] = 'a'
        expired = cache.expire(time=150)
        self.assertEqual(expired, [(1, 'a')])
        self.assertNotIn(1, cache)

    def test_expire_with_explicit_time_not_expired(self):
        """Test expire with explicit time that doesn't expire items."""
        timer = FakeTimer(time_value=0)
        cache = TTLCache(maxsize=10, ttl=100, timer=timer)
        cache[1] = 'a'
        expired = cache.expire(time=50)
        self.assertEqual(expired, [])
        self.assertIn(1, cache)
