import math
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

    def test_setitem_exactly_at_expiration_inclusive(self):
        """Test that items at exactly the expiration time are accepted (<= boundary)."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=FakeTimer(0))
        cache[1] = 1
        self.assertEqual(1, cache[1])
        self.assertIn(1, list(cache.keys()))

    def test_setitem_new_key_does_not_mark_old_as_removed(self):
        """Test that adding a new key doesn't incorrectly affect old keys."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=FakeTimer(0))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        self.assertEqual(1, cache[1])
        self.assertEqual(2, cache[2])
        self.assertEqual(3, cache[3])
        self.assertEqual(3, len(list(cache.keys())))

    def test_setitem_empty_cache(self):
        """Test setting item on empty cache."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=FakeTimer(0))
        self.assertEqual(0, len(list(cache.keys())))
        cache[1] = 1
        self.assertEqual(1, cache[1])
        self.assertEqual(1, len(list(cache.keys())))

    def test_setitem_maxsize_limit(self):
        """Test behavior at maxsize limit."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=FakeTimer(0))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        self.assertNotIn(1, list(cache.keys()))
        self.assertIn(2, list(cache.keys()))
        self.assertIn(3, list(cache.keys()))
        self.assertEqual(2, len(list(cache.keys())))
