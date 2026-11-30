import math
import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer that returns a fixed time value."""

    def __init__(self, start_time=0):
        self._time = start_time

    def __call__(self):
        return self._time

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def __setitem__(self, key, value):
        pass

    def __getitem__(self, key):
        return self._time

    def __iter__(self):
        return iter([])

class FakeTimerWithSetitem(FakeTimer):
    """Fake timer that supports setitem for expires comparison."""

    def __init__(self, start_time=0):
        super().__init__(start_time)
        self._expires = {}

    def setitem(self, key, value):
        self._expires[key] = value

    def getitem(self, key):
        return self._expires.get(key, self._time)

class TLRUCacheIterTest(unittest.TestCase):
    """Test TLRUCache.__iter__ method."""

    def test_iter_valid_entries(self):
        """Test that iteration yields valid (not expired, not removed) entries."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=FakeTimer())
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        result = list(cache)
        self.assertEqual(result, [1, 2, 3])

    def test_iter_removed_entries(self):
        """Test that iteration excludes removed entries."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=FakeTimer())
        cache[1] = 1
        cache[2] = 2
        del cache[1]
        result = list(cache)
        self.assertEqual(result, [2])

    def test_iter_empty_cache(self):
        """Test iteration on an empty cache."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=FakeTimer())
        result = list(cache)
        self.assertEqual(result, [])

    def test_iter_single_entry(self):
        """Test iteration with exactly one entry."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=FakeTimer())
        cache[1] = 1
        result = list(cache)
        self.assertEqual(result, [1])

    def test_iter_boundary_not_expired(self):
        """Test iteration just before expiry."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 10, timer=FakeTimer())
        cache[1] = 1
        cache._time = 9
        result = list(cache)
        self.assertEqual(result, [1])

    def test_iter_multiple_operations(self):
        """Test iteration after multiple add/remove operations."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=FakeTimer())
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        del cache[2]
        cache[4] = 4
        del cache[3]
        result = list(cache)
        self.assertEqual(result, [1, 4])
if __name__ == '__main__':
    unittest.main()
