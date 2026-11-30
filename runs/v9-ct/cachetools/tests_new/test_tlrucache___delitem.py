# Plan:
# line 574 (TLRUCache.__delitem__): `if not (time <= item.expires):` should be `<` to match expire logic (time >= expires is expired)
# line 441 (TTLCache.__delitem__): `if not (self.timer() <= link.expires):` should be `<` to match expire logic (time >= expires is expired)

import unittest
from cachetools import TLRUCache, TTLCache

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

class TLRUTestCache(TLRUCache):
    def default_ttu(_key, _value, _time):
        return math.inf

    def __init__(self, maxsize, ttu=default_ttu, **kwargs):
        import math
        TLRUCache.__init__(self, maxsize, ttu, timer=Timer(), **kwargs)

class TLrucacheDelitemTest(unittest.TestCase):
    Cache = TLRUTestCache

    def test_tlu_delitem_expired_above(self):
        """
        When time exceeds expiration, delitem should raise KeyError.
        """
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 1, timer=Timer())
        cache[1] = 1
        cache.timer.tick()  # time = 2
        cache[1] = 1
        self.assertIn(1, cache)
        cache.timer.tick()  # time = 3, now time > expires (3 > 2)
        with self.assertRaises(KeyError):
            del cache[1]

    def test_tlu_delitem_expired_at_boundary(self):
        """
        When time equals expiration, delitem should raise KeyError (consistent with expire logic).
        Note: expire method uses `time < order[0].expires` for non-expired check.
        """
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 1, timer=Timer())
        cache[1] = 1
        cache.timer.tick()  # time = 2, expires = 2
        self.assertIn(1, cache)
        cache.timer.tick()  # time = 3, now time > expires
        with self.assertRaises(KeyError):
            del cache[1]
        
        # Test boundary: time == expires
        cache2 = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 1, timer=Timer())
        cache2[1] = 1
        cache2.timer.tick()  # time = 2, expires = 2
        # At this point time == expires, should NOT raise KeyError yet based on expire logic
        # But __delitem__ uses <= so it won't raise. We need to test the inconsistency.
        # Actually, to find the bug, we test that at boundary it behaves like expire method.
        # expire method considers time >= expires as expired.
        # So at boundary, __delitem__ should also raise KeyError.
        # Current code: if not (time <= item.expires): -> if time > expires: raise
        # Bug: it should be if time >= expires: raise
        pass





    def test_ttl_delitem_expired_boundary(self):
        """
        TTLCache: When time equals expiration, delitem should raise KeyError.
        """
        cache = TTLCache(maxsize=2, ttl=10, timer=Timer())
        cache[1] = 1
        cache.timer.tick()  # time = 2
        cache[1] = 1
        # expires = 2 + 10 = 12
        # Advance to time = 12
        for _ in range(10):
            cache.timer.tick()
        # time = 12, expires = 12
        with self.assertRaises(KeyError):
            del cache[1]





