"""Tests for TTLCache.__getitem__ boundary conditions."""
import math
import unittest

from cachetools import TTLCache


class Timer:
    def __init__(self, auto=False):
        self.auto = auto
        self.time = 0

    def __call__(self):
        if self.auto:
            self.time += 1
        return self.time

    def tick(self):
        self.time += 1


class TTLTestCache(TTLCache):
    def __init__(self, maxsize, ttl=math.inf, **kwargs):
        TTLCache.__init__(self, maxsize, ttl=ttl, timer=Timer(), **kwargs)


class TTLCacheGetItemTest(unittest.TestCase):
    Cache = TTLTestCache

    def test_getitem_expired_boundary(self):
        """Test that items expiring exactly at their TTL are still accessible.
        
        According to the code: expired = not (self.timer() <= link.expires)
        Items should be accessible when current_time <= expires (i.e., not expired).
        """
        cache = TTLTestCache(maxsize=2, ttl=2, timer=Timer())
        
        # Set time to 0, expires at 2
        cache[1] = 1
        self.assertEqual(1, cache[1])
        
        # Advance time to exactly 2 (should still be accessible)
        cache.timer.tick()  # time = 1
        cache.timer.tick()  # time = 2
        self.assertEqual(1, cache[1])
        
        # Advance time to 3 (should be expired)
        cache.timer.tick()  # time = 3
        with self.assertRaises(KeyError):
            cache[1]

    def test_getitem_not_in_cache(self):
        """Test that accessing a non-existent key raises KeyError.
        
        When key is not in __links, the code sets expired = False,
        which is wrong - it should raise KeyError.
        """
        cache = TTLTestCache(maxsize=2, ttl=2, timer=Timer())
        
        # Key doesn't exist
        with self.assertRaises(KeyError):
            cache[1]

    def test_getitem_contains_boundary(self):
        """Test that __contains__ uses correct boundary for expiration.
        
        According to code: return self.timer() < link.expires
        Items should be considered present when current_time < expires.
        """
        cache = TTLTestCache(maxsize=2, ttl=2, timer=Timer(auto=True))
        
        cache[1] = 1
        
        # At time 1, expires at 2, should be present
        self.assertIn(1, cache)
        
        # At time 2, expires at 2, should NOT be present (< not <=)
        self.assertNotIn(1, cache)

    def test_getitem_iter_boundary(self):
        """Test that iteration respects expiration boundary.
        
        According to code: if time < curr.expires: yield curr.key
        Items should be yielded when current_time < expires.
        """
        cache = TTLTestCache(maxsize=2, ttl=2, timer=Timer(auto=True))
        
        cache[1] = 1
        
        # At time 1, should yield key 1
        keys = list(cache)
        self.assertIn(1, keys)
        
        # At time 2, should not yield key 1
        keys = list(cache)
        self.assertNotIn(1, keys)
