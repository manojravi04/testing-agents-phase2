import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer that returns a fixed time value and supports advance."""

    def __init__(self, start_time=0):
        self._time = start_time

    def __call__(self):
        return self._time

    def advance(self, delta):
        self._time += delta

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

class TLRUCacheIterTest(unittest.TestCase):
    """Tests for TLRUCache.__iter__ method."""

    def test_iter_empty_cache(self):
        """Iteration over empty cache yields nothing."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=FakeTimer())
        self.assertEqual([], list(cache))

    def test_iter_valid_items(self):
        """Iteration yields keys of valid (non-expired) items."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=FakeTimer())
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        self.assertEqual([1, 2, 3], list(cache))

    def test_iter_removed_items(self):
        """Iteration excludes removed items."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=FakeTimer())
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        del cache[2]
        self.assertEqual([1, 3], list(cache))

    def test_iter_order_preserved(self):
        """Iteration preserves insertion order of valid items."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=FakeTimer())
        cache[10] = 10
        cache[20] = 20
        cache[30] = 30
        cache[40] = 40
        cache[50] = 50
        self.assertEqual([10, 20, 30, 40, 50], list(cache))
if __name__ == '__main__':
    unittest.main()
