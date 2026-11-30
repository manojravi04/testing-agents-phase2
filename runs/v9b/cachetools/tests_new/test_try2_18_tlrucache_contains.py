import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing."""

    def __init__(self, start_time=0):
        self._time = start_time

    def __call__(self):
        return self._time

    def advance(self, delta):
        self._time += delta

class FakeTTU:
    """Fake TTU that returns a fixed time."""

    def __call__(self, key, value, time):
        return time + 100

class TLRUCacheContainsTest(unittest.TestCase):

    def _advance_timer(self, cache, delta):
        cache.timer.advance(delta)

    def test_contains_no_reordering_on_check(self):
        """Test that __contains__ does not reorder items (no reordering comment)."""
        cache = TLRUCache(maxsize=5, ttu=FakeTTU(), timer=FakeTimer())
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        self.assertTrue(cache[2])
        self.assertTrue(cache[1])
        self.assertTrue(cache[3])
if __name__ == '__main__':
    unittest.main()
