import unittest
import math
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer that returns a fixed value."""

    def __init__(self, start_time=0):
        self.current_time = start_time

    def __call__(self):
        return self.current_time

class TLRUTestCache(TLRUCache):
    """Test cache subclass with proper ttu implementation."""

    def __init__(self, maxsize, ttu=None, **kwargs):
        if ttu is None:
            ttu = lambda k, v, t: t + 100
        super().__init__(maxsize, ttu, timer=FakeTimer(), **kwargs)

class TLRUCacheExpireTest(unittest.TestCase):
    """Tests for TLRUCache.expire method focusing on unchecked lines."""

    def test_expire_with_explicit_time_none(self):
        """Test that time=None is handled correctly (line 594)."""
        timer = FakeTimer(start_time=100)
        cache = TLRUTestCache(maxsize=5, timer=timer)
        cache[1] = 100
        timer.current_time = 100
        expired = cache.expire()
        self.assertEqual([], expired)
        self.assertEqual(100, cache[1])

    def test_expire_with_explicit_time(self):
        """Test that explicit time parameter is used (line 594)."""
        timer = FakeTimer(start_time=100)
        cache = TLRUTestCache(maxsize=5, timer=timer)
        cache[1] = 100
        expired = cache.expire(time=200)
        self.assertEqual([], expired)
        self.assertEqual(100, cache[1])

    def test_expire_with_explicit_time_past(self):
        """Test that explicit time parameter removes expired items."""
        timer = FakeTimer(start_time=100)
        cache = TLRUTestCache(maxsize=5, timer=timer)
        cache[1] = 100
        expired = cache.expire(time=201)
        self.assertEqual([(1, 100)], expired)
        self.assertNotIn(1, cache)

    def test_expire_empty_cache(self):
        """Test expire on empty cache."""
        timer = FakeTimer(start_time=100)
        cache = TLRUTestCache(maxsize=5, timer=timer)
        expired = cache.expire()
        self.assertEqual([], expired)

    def test_expire_single_item_not_expired(self):
        """Test single item that hasn't expired."""
        timer = FakeTimer(start_time=100)
        cache = TLRUTestCache(maxsize=1, timer=timer)
        cache[1] = 100
        expired = cache.expire()
        self.assertEqual([], expired)
        self.assertEqual(100, cache[1])

    def test_expire_single_item_expired(self):
        """Test single item that has expired."""
        timer = FakeTimer(start_time=100)
        cache = TLRUTestCache(maxsize=1, timer=timer)
        cache[1] = 100
        timer.current_time = 250
        expired = cache.expire()
        self.assertEqual([(1, 100)], expired)
        self.assertNotIn(1, cache)
if __name__ == '__main__':
    unittest.main()
