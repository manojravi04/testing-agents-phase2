import unittest
import math
from cachetools import TLRUCache

class FakeTimer:
    """A fake timer for testing that returns a fixed time."""

    def __init__(self, start_time=0):
        self._time = start_time

    def __enter__(self):
        return self._time

    def __exit__(self, *args):
        pass

    def __call__(self):
        return self._time

    def __iter__(self):
        return iter([self._time])

    def __next__(self):
        raise StopIteration

class TLRUCacheDelItemTest(unittest.TestCase):
    """Tests for TLRUCache.__delitem__ focusing on expiry boundary conditions."""

    def _make_cache(self, maxsize, ttu=None, timer_start=0):
        """Create a TLRUCache with a fake timer."""
        if ttu is None:
            ttu = lambda k, v, t: t + 100
        timer = FakeTimer(timer_start)
        return TLRUCache(maxsize=maxsize, ttu=ttu, timer=timer)

    def test_delete_unexpired_item(self):
        """Deleting an item well before expiry should succeed."""
        cache = self._make_cache(maxsize=10, timer_start=0)
        cache[1] = 1
        self.assertEqual(1, cache[1])
        del cache[1]
        self.assertNotIn(1, cache)

    def test_delete_at_exactly_expiry_time(self):
        """Deleting an item at exactly its expiry time should succeed."""
        cache = self._make_cache(maxsize=10, timer_start=100)
        cache[1] = 1
        self.assertEqual(1, cache[1])
        del cache[1]
        self.assertNotIn(1, cache)

    def test_delete_multiple_items_success(self):
        """Deleting multiple unexpired items should all succeed."""
        cache = self._make_cache(maxsize=10, timer_start=0)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        del cache[1]
        del cache[2]
        del cache[3]
        self.assertNotIn(1, cache)
        self.assertNotIn(2, cache)
        self.assertNotIn(3, cache)

    def test_delete_mixed_expiry_times(self):
        """Deleting items with different expiry times should work correctly."""
        cache = self._make_cache(maxsize=10, timer_start=50)
        cache[1] = 1
        cache[2] = 2
        self.assertEqual(1, cache[1])
        self.assertEqual(2, cache[2])
        del cache[1]
        self.assertNotIn(1, cache)
        self.assertEqual(2, cache[2])
        del cache[2]
        self.assertNotIn(2, cache)

    def test_delete_nonexistent_item_raises_keyerror(self):
        """Deleting an item that was never added should raise KeyError."""
        cache = self._make_cache(maxsize=10, timer_start=0)
        with self.assertRaises(KeyError):
            del cache[1]

    def test_delete_item_after_adding_more(self):
        """Deleting an item after adding more items should work if not expired."""
        cache = self._make_cache(maxsize=10, timer_start=0)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        del cache[1]
        self.assertNotIn(1, cache)
        self.assertEqual(2, cache[2])
        self.assertEqual(3, cache[3])
if __name__ == '__main__':
    unittest.main()
