import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer that returns a fixed value and can be advanced."""

    def __init__(self, start=0):
        self._time = start

    def __call__(self):
        return self._time

    def advance(self, delta=1):
        self._time += delta

class TLRUCacheTest(unittest.TestCase):

    def test_expire_empty_cache(self):
        """Test expire on empty cache."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=FakeTimer(0))
        timer = cache.timer
        expired = cache.expire()
        self.assertEqual(expired, [])
        self.assertEqual(len(cache), 0)
