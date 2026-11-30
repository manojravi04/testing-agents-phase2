import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing."""

    def __init__(self, start=0):
        self._time = start
        self._calls = []

    def __enter__(self):
        return self._time

    def __exit__(self, *args):
        pass

    def __call__(self):
        self._calls.append(self._time)
        return self._time

class TLRUCacheTest(unittest.TestCase):

    def test_single_item_cache(self):
        """Test cache with maxsize=1."""
        cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: t + 100, timer=FakeTimer(0))
        cache[1] = 1
        self.assertEqual(1, cache[1])
        self.assertEqual(1, len(list(cache.keys())))
        self.assertEqual([1], list(cache.keys()))

    def test_cache_with_larger_maxsize(self):
        """Test cache with maxsize=5 and multiple items."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=FakeTimer(0))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        cache[4] = 4
        cache[5] = 5
        self.assertEqual(5, len(list(cache.keys())))
        self.assertEqual(1, cache[1])
        self.assertEqual(5, cache[5])

    def test_timer_advances_during_operations(self):
        """Test cache when timer advances between operations."""
        timer = FakeTimer(0)
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 10, timer=timer)
        cache[1] = 1
        cache.timer._time = 5
        cache[2] = 2
        cache.timer._time = 15
        cache[3] = 3
        self.assertIn(1, list(cache.keys()))
        self.assertIn(2, list(cache.keys()))
        self.assertIn(3, list(cache.keys()))

    def test_cache_with_zero_ttl(self):
        """Test cache with zero time-to-use."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t, timer=FakeTimer(0))
        cache[1] = 1
        self.assertIn(1, list(cache.keys()))
        _ = cache[1]
        self.assertIn(1, list(cache.keys()))

    def test_cache_with_large_ttl(self):
        """Test cache with very large time-to-use."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 1000000, timer=FakeTimer(0))
        cache[1] = 1
        cache[2] = 2
        cache.timer._time = 100000
        self.assertIn(1, list(cache.keys()))
        self.assertIn(2, list(cache.keys()))

    def test_cache_with_many_operations_sequence(self):
        """Test cache with a longer sequence of operations."""
        cache = TLRUCache(maxsize=4, ttu=lambda k, v, t: t + 100, timer=FakeTimer(0))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        cache[4] = 4
        _ = cache[2]
        _ = cache[3]
        cache[5] = 5
        self.assertNotIn(1, list(cache.keys()))
        self.assertIn(2, list(cache.keys()))
        self.assertIn(3, list(cache.keys()))
        self.assertIn(4, list(cache.keys()))
        self.assertIn(5, list(cache.keys()))
        self.assertEqual(4, len(list(cache.keys())))
