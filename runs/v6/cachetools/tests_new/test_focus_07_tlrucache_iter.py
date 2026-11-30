"""Tests for TLRUCache.__iter__ focusing on mutation analysis lines."""
import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer that returns a fixed time."""

    def __init__(self, initial_time=0):
        self._time = initial_time

    def __enter__(self):
        return self._time

    def __exit__(self, *args):
        pass

class TLRUTestCache(TLRUCache):
    """Test cache with infinite TTU to focus on iteration logic."""

    def default_ttu(self, _key, _value, _time):
        return float('inf')

class TLRUCacheIterationTest(unittest.TestCase):
    """Tests for TLRUCache.__iter__ method."""

    def _make_cache(self, timer=None):
        """Create a test cache with optional custom timer."""
        if timer is None:
            timer = FakeTimer()
        return TLRUTestCache(maxsize=10, ttu=lambda k, v, t: float('inf'), timer=timer)

    def test_iter_empty_cache(self):
        """Empty cache should yield nothing."""
        cache = self._make_cache(FakeTimer(0))
        result = list(cache)
        self.assertEqual(result, [])
if __name__ == '__main__':
    unittest.main()
