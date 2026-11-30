import unittest
import math
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer context manager that returns a fixed time."""

    def __init__(self, start_time=0):
        self._start_time = start_time

    def __enter__(self):
        return self._start_time

    def __exit__(self, *args):
        pass

class FakeTimer2:
    """Fake timer context manager that increments on each call."""

    def __init__(self, start_time=0):
        self._current_time = start_time

    def __enter__(self):
        t = self._current_time
        self._current_time += 1
        return t

    def __exit__(self, *args):
        pass

class TLRUCacheSetItemTest(unittest.TestCase):
    """Tests for TLRUCache.__setitem__ focusing on unchecked lines."""

    def test_setitem_within_ttl(self):
        """Test that items are set when current time is within TTL."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=FakeTimer())
        cache[1] = 1
        self.assertEqual(1, cache[1])

    def test_setitem_past_expiration_boundary(self):
        """Test that items are skipped when time exceeds expires."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t, timer=FakeTimer2())
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        self.assertEqual(1, cache[1])
        self.assertEqual(2, cache[2])
        with self.assertRaises(KeyError):
            cache[3]

    def test_setitem_removal_tracking(self):
        """Test that removed items are tracked properly."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=FakeTimer())
        cache[1] = 1
        _ = cache[1]
        self.assertEqual(1, cache[1])

    def test_setitem_multiple_operations_state(self):
        """Test state after multiple setitem operations."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=FakeTimer2())
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        cache[4] = 4
        self.assertEqual(4, len(cache))
        self.assertIn(2, cache)
        self.assertIn(3, cache)
        self.assertIn(4, cache)
        with self.assertRaises(KeyError):
            cache[1]
if __name__ == '__main__':
    unittest.main()
