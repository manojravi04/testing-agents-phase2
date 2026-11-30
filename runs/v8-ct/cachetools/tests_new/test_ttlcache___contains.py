# line 408: reached by __contains__; documented result: item should be present at exact expiry (<= not <)
# The bug is using < instead of <= in the comparison, making items disappear at exact expiry time
# while other parts of the code (expire method) use <= consistently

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


class TestTTLCacheContains(unittest.TestCase):
    def test_item_present_at_exact_expiry(self):
        """Item should be present when timer equals expires time (at boundary).
        
        From documentation: Items expire when they have 'exceeded their time-to-live'.
        At exact expiry (timer == expires), the item has not exceeded TTL yet.
        """
        timer = Timer()
        cache = TTLCache(maxsize=2, ttl=10, timer=timer)
        cache[1] = 1
        
        # At time 0, item should be present
        self.assertIn(1, cache)
        
        # Advance timer to exactly expiry time (0 + 10 = 10)
        for _ in range(10):
            timer.tick()
        
        # At exact expiry time, item should still be present
        self.assertIn(1, cache)




    def test_contains_with_larger_ttl(self):
        """Test with different TTL values."""
        timer = Timer()
        cache = TTLCache(maxsize=2, ttl=5, timer=timer)
        cache[1] = 1
        
        # Advance to exact expiry
        for _ in range(5):
            timer.tick()
        
        # Should still be present at exact expiry
        self.assertIn(1, cache)

    def test_contains_with_smaller_ttl(self):
        """Test with smaller TTL values."""
        timer = Timer()
        cache = TTLCache(maxsize=2, ttl=3, timer=timer)
        cache[1] = 1
        
        # Advance to exact expiry
        for _ in range(3):
            timer.tick()
        
        # Should still be present at exact expiry
        self.assertIn(1, cache)





if __name__ == '__main__':
    unittest.main()
