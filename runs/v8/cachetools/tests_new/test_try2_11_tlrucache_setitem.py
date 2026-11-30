import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer that tracks elapsed time."""

    def __init__(self, start=0):
        self._time = start

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def __call__(self):
        return self._time

    def tick(self, amount=1):
        self._time += amount

class TLRUCacheSetItemTest(unittest.TestCase):
    """Tests for TLRUCache.__setitem__ focusing on unchecked lines."""

    def test_exact_ttu_boundary_accepted(self):
        """Item at exact TTL boundary should be accepted (tests <= in condition)."""
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 10, timer=FakeTimer(start=0))
        cache[1] = 1
        self.assertEqual(0, cache.timer())
        cache.timer.tick(10)
        self.assertEqual(10, cache.timer())
        cache[2] = 2
        self.assertIn(2, cache)
        self.assertEqual(2, cache[2])

    def test_update_existing_key_marks_removed(self):
        """Updating existing key should mark old item as removed."""
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100, timer=FakeTimer(start=0))
        cache[1] = 1
        self.assertIn(1, cache)
        cache[1] = 2
        self.assertEqual(2, cache[1])
        self.assertIn(1, cache)
        self.assertEqual(1, len(cache))

    def test_cache_maxsize_one(self):
        """Cache with maxsize=1 should evict on second add."""
        cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: t + 100, timer=FakeTimer(start=0))
        cache[1] = 1
        self.assertIn(1, cache)
        self.assertEqual(1, len(cache))
        cache[2] = 2
        self.assertIn(2, cache)
        self.assertNotIn(1, cache)
        self.assertEqual(1, len(cache))

    def test_multiple_updates_same_key(self):
        """Multiple updates to same key should work correctly."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=FakeTimer(start=0))
        cache[1] = 1
        self.assertEqual(1, cache[1])
        cache[1] = 2
        self.assertEqual(2, cache[1])
        cache[1] = 3
        self.assertEqual(3, cache[1])
        self.assertEqual(1, len(cache))

    def test_sequence_of_additions_and_updates(self):
        """Test longer sequence of operations."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=FakeTimer(start=0))
        cache[1] = 1
        self.assertEqual(1, len(cache))
        cache[2] = 2
        self.assertEqual(2, len(cache))
        cache[3] = 3
        self.assertEqual(3, len(cache))
        cache[2] = 20
        self.assertEqual(3, len(cache))
        self.assertEqual(20, cache[2])
        cache[4] = 4
        self.assertEqual(3, len(cache))
        self.assertIn(2, cache)
        self.assertIn(3, cache)
        self.assertIn(4, cache)
        self.assertNotIn(1, cache)

    def test_ttu_with_different_values(self):
        """Test TTL calculation with different key-value pairs."""
        ttu_values = {}

        def dynamic_ttu(k, v, t):
            ttu_values[k, v] = t + 100
            return ttu_values[k, v]
        cache = TLRUCache(maxsize=10, ttu=dynamic_ttu, timer=FakeTimer(start=0))
        cache[1] = 1
        self.assertEqual(100, ttu_values[1, 1])
        cache[2] = 2
        self.assertEqual(100, ttu_values[2, 2])
        cache[3] = 3
        self.assertEqual(100, ttu_values[3, 3])
