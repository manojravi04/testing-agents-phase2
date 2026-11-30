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

class TLRUCacheIterTest(unittest.TestCase):
    """Test TLRUCache.__iter__ method."""

    def test_iter_just_before_expiry(self):
        """Test iteration when time is just before expiry - should be included."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 10, timer=FakeTimer())
        cache[1] = 1
        cache._time = 9
        result = list(cache)
        self.assertEqual(result, [1])

    def test_iter_removed_not_expired(self):
        """Test iteration when entry is removed but not expired - should be excluded."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=FakeTimer())
        cache[1] = 1
        cache[2] = 2
        del cache[1]
        result = list(cache)
        self.assertEqual(result, [2])

    def test_iter_both_expired_and_removed(self):
        """Test iteration when entry is both expired and removed - should be excluded."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 10, timer=FakeTimer())
        cache[1] = 1
        cache._time = 15
        del cache[1]
        result = list(cache)
        self.assertEqual(result, [])

    def test_iter_cache_with_all_valid(self):
        """Test iteration when all entries are valid."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=FakeTimer())
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        cache._time = 50
        result = list(cache)
        self.assertEqual(result, [1, 2, 3])
if __name__ == '__main__':
    unittest.main()
