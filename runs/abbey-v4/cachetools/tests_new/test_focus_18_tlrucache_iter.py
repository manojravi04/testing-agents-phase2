"""Tests for TLRUCache.__iter__ focusing on edge cases and mutation analysis."""
import unittest
from unittest import mock
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing."""

    def __init__(self, start=0):
        self._time = start
        self._frozen = False
        self._frozen_value = None

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def __call__(self):
        if self._frozen:
            return self._frozen_value
        return self._time

    def freeze(self, value):
        self._frozen = True
        self._frozen_value = value

class TimerCache(TLRUCache):
    """TLRUCache with a custom timer for testing."""

    def default_ttu(self, key, value, time):
        return float('inf')

    def __init__(self, maxsize, ttu=None, **kwargs):
        if ttu is None:
            ttu = self.default_ttu
        super().__init__(maxsize, ttu, timer=FakeTimer(), **kwargs)

class TestTLRUCacheIter(unittest.TestCase):
    """Tests for TLRUCache.__iter__ method."""

    def test_empty_cache_iterates_no_items(self):
        """Empty cache should yield no items."""
        cache = TimerCache(maxsize=2)
        items = list(cache)
        self.assertEqual(items, [])

    def test_cache_with_valid_items_yields_all(self):
        """Cache with valid (unexpired, not removed) items should yield all."""
        cache = TimerCache(maxsize=2)
        cache[1] = 1
        cache[2] = 2
        items = list(cache)
        self.assertEqual(set(items), {1, 2})

    def test_cache_with_removed_items_excludes_removed(self):
        """Cache with removed items should exclude them from iteration."""
        cache = TimerCache(maxsize=2)
        cache[1] = 1
        del cache[1]
        cache[2] = 2
        items = list(cache)
        self.assertEqual(items, [2])

    def test_cache_with_item_at_exact_expiration_boundary(self):
        """Item at exact expiration boundary (time == expires) should be excluded."""
        cache = TimerCache(maxsize=2)
        cache[1] = 1
        cache[2] = 2
        cache.timer.freeze(100)
        items = list(cache)
        self.assertEqual(items, [2])

    def test_cache_with_item_just_before_expiration(self):
        """Item just before expiration (time < expires) should be included."""
        cache = TimerCache(maxsize=2)
        cache[1] = 1
        cache[2] = 2
        cache.timer.freeze(99)
        items = list(cache)
        self.assertEqual(set(items), {1, 2})

    def test_cache_iterates_only_unremoved_items(self):
        """Iteration should only include items that are not removed."""
        cache = TimerCache(maxsize=3)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        del cache[2]
        items = list(cache)
        self.assertEqual(set(items), {1, 3})

    def test_cache_iterates_after_multiple_operations(self):
        """Cache iteration works correctly after multiple add/remove operations."""
        cache = TimerCache(maxsize=3)
        cache[1] = 1
        cache[2] = 2
        del cache[1]
        cache[3] = 3
        cache[4] = 4
        cache.timer.freeze(0)
        items = list(cache)
        self.assertEqual(set(items), {2, 3, 4})
if __name__ == '__main__':
    unittest.main()
