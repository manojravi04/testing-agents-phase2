"""
Test plan for TTLCache bugs:
# line 408: __contains__ uses < instead of <= at expiration boundary
# line 416: __getitem__ uses <= (correct)
# line 441: __delitem__ uses <= (correct)
# line 441: expire uses < instead of <= at expiration boundary
# line 450: __iter__ uses < instead of <= at expiration boundary
"""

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
    def __init__(self, maxsize, ttl=10, **kwargs):
        TTLCache.__init__(self, maxsize, ttl=ttl, timer=Timer(), **kwargs)


class TestTTLCache(unittest.TestCase):

    def test_contains_at_expiry(self):
        """Key should be in cache at exact expiration time (timer() <= expires)."""
        cache = TTLTestCache(maxsize=1, ttl=1)
        cache[1] = 1
        cache.timer.tick()  # time = 1, expires at 1
        self.assertIn(1, cache)











    def test_iter_at_expiry(self):
        """Items should be yielded at exact expiration time."""
        cache = TTLTestCache(maxsize=2, ttl=1)
        cache[1] = 1
        cache[2] = 2
        cache.timer.tick()  # time = 1, expires at 1
        self.assertEqual(set(cache), {1, 2})







