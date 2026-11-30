import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing."""

    def __init__(self, start=0):
        self._time = start
        self._frozen = False
        self._frozen_time = None

    def __enter__(self):
        self._frozen = True
        return self._frozen_time if self._frozen_time is not None else self._time

    def __exit__(self, *args):
        self._frozen = False

    def __call__(self):
        return self._time

    def __iter__(self):
        return self

    def __next__(self):
        self._time += 1
        raise StopIteration

class FakeTimerWithTime(FakeTimer):
    """Fake timer that supports time() calls."""

    def __call__(self):
        return self._time

class TLRUCacheIterTest(unittest.TestCase):

    def test_iter_empty_cache(self):
        """Test iteration on empty cache yields nothing."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=FakeTimerWithTime(start=0))
        keys = list(cache)
        self.assertEqual(keys, [])

    def test_iter_valid_entries(self):
        """Test iteration yields all valid, non-expired entries."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=FakeTimerWithTime(start=0))
        cache[1] = 100
        cache[2] = 200
        cache[3] = 300
        keys = list(cache)
        self.assertEqual(set(keys), {1, 2, 3})

    def test_iter_expired_entries_excluded(self):
        """Test iteration excludes entries that have expired."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 10, timer=FakeTimerWithTime(start=0))
        cache[1] = 100
        cache[2] = 200
        cache.timer._time = 15
        keys = list(cache)
        self.assertEqual(set(keys), {1, 2})

    def test_iter_removed_entries_excluded(self):
        """Test iteration excludes entries that have been removed."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=FakeTimerWithTime(start=0))
        cache[1] = 100
        cache[2] = 200
        del cache[1]
        keys = list(cache)
        self.assertEqual(set(keys), {2})

    def test_iter_single_valid_entry(self):
        """Test iteration with single valid entry."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=FakeTimerWithTime(start=0))
        cache[1] = 100
        keys = list(cache)
        self.assertEqual(keys, [1])

    def test_iter_boundary_just_before_expiry(self):
        """Test iteration just before entry expires."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 10, timer=FakeTimerWithTime(start=0))
        cache[1] = 100
        cache.timer._time = 9
        keys = list(cache)
        self.assertEqual(keys, [1])

    def test_iter_order_preserved(self):
        """Test iteration preserves insertion order for valid entries."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=FakeTimerWithTime(start=0))
        cache[1] = 100
        cache[2] = 200
        cache[3] = 300
        keys = list(cache)
        self.assertEqual(keys, [1, 2, 3])
if __name__ == '__main__':
    unittest.main()
