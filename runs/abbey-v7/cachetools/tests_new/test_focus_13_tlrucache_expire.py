import math
import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing."""

    def __init__(self, initial=0):
        self._time = initial

    def __call__(self):
        return self._time

    def advance(self, delta=1):
        self._time += delta

class TLRUTestCache(TLRUCache):
    """TLRUCache with fake timer for testing."""

    def default_ttu(_key, _value, _time):
        return math.inf

    def __init__(self, maxsize, ttu=default_ttu, **kwargs):
        TLRUCache.__init__(self, maxsize, ttu, timer=FakeTimer(), **kwargs)

class TLRUCacheExpireTest(unittest.TestCase):
    Cache = TLRUTestCache

    def test_expire_empty_cache(self):
        """Test expire on empty cache."""
        cache = self.Cache(maxsize=5)
        expired = cache.expire()
        self.assertEqual([], expired)
        self.assertEqual(0, len(cache))
