# Line 441: reached by del cache[key]; documented result: item expires at timer() == expires
# (from line 408: timer() < expires means not expired, so timer() >= expires means expired)

import unittest
from cachetools import TTLCache


class Timer:
    """Fake timer for testing."""
    def __init__(self, auto=False):
        self.auto = auto
        self.time = 0

    def __call__(self):
        if self.auto:
            self.time += 1
        return self.time

    def tick(self):
        self.time += 1


class TestTTLCacheDelitem(unittest.TestCase):
    """Tests for TTLCache.__delitem__ method."""

    def test_delitem_expired_at_exact_time_raises_keyerror(self):
        """Test that delitem raises KeyError when item is exactly at expiry time.
        
        From line 408: `return self.timer() < link.expires` - this returns True
        when item is NOT expired, meaning item is expired when timer() >= expires.
        At exact expiry time (timer() == expires), item should be expired.
        """
        timer = Timer()
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        
        cache[1] = 1
        
        # At time 0, item is valid (expires at time 10)
        self.assertIn(1, cache)
        self.assertEqual(cache[1], 1)
        
        # Tick 10 times to reach time 10 (exact expiry time)
        for _ in range(10):
            timer.tick()
        
        # At exact expiry time, item should be expired and raise KeyError
        with self.assertRaises(KeyError):
            del cache[1]







    def test_delitem_with_zero_ttl_expires_immediately(self):
        """Test that items with zero TTL expire immediately.
        
        From line 408: `return self.timer() < link.expires` - this returns False
        when timer() >= expires (which is immediate for zero TTL).
        """
        timer = Timer()
        cache = TTLCache(maxsize=10, ttl=0, timer=timer)
        
        cache[1] = 1
        
        # Item should expire immediately (timer() == 0, expires == 0)
        with self.assertRaises(KeyError):
            del cache[1]



if __name__ == '__main__':
    unittest.main()
