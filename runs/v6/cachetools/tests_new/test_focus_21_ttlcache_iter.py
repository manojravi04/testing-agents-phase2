import math
import unittest
from cachetools import TTLCache

class Timer:
    """Fake timer for testing."""

    def __init__(self, start=0):
        self.time = start

    def __enter__(self):
        return self.time

    def __exit__(self, *args):
        pass

class TTLTestCache(TTLCache):

    def __init__(self, maxsize, ttl=math.inf, **kwargs):
        timer = kwargs.pop('timer', None)
        if timer is None:
            timer = Timer()
        TTLCache.__init__(self, maxsize, ttl=ttl, timer=timer, **kwargs)

class TestTTLCacheIter(unittest.TestCase):
    Cache = TTLTestCache

    def test_iter_empty_cache(self):
        """Empty cache should yield nothing."""
        cache = self.Cache(maxsize=5, ttl=10)
        keys = list(cache)
        self.assertEqual(keys, [])
if __name__ == '__main__':
    unittest.main()
