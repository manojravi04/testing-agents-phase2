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

    def test_contains_valid_item(self):
        """Test that valid (non-expired) items return True."""
        cache = TLRUCache(maxsize=2, ttu=FakeTTU(), timer=FakeTimer())
        cache[1] = 1
        self.assertTrue(cache[1])

    def test_contains_after_multiple_operations(self):
        """Test state after multiple operations."""
        cache = TLRUCache(maxsize=3, ttu=FakeTTU(), timer=FakeTimer())
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        self.assertTrue(cache[1])
        self.assertTrue(cache[2])
        self.assertTrue(cache[3])

    def _advance_timer(self, cache, delta):
        """Helper to advance the timer by delta."""
        cache._timer.advance(delta)
if __name__ == '__main__':
    unittest.main()
