import unittest
from unittest import mock
import math
import heapq
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing."""

    def __init__(self, start=0):
        self._time = start
        self._call_count = 0

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def __call__(self):
        self._call_count += 1
        return self._time

    def reset(self):
        self._time = 0
        self._call_count = 0

class FakeTTU:
    """Fake TTL function for testing."""

    def __init__(self, ttl):
        self._ttl = ttl

    def __call__(self, key, value, time):
        return time + self._ttl

class TLRUCacheTest(unittest.TestCase):
    """Tests for TLRUCache.__setitem__ focusing on unchecked lines."""

    def test_setitem_updates_existing_key(self):
        """Test that updating an existing key works correctly."""
        cache = TLRUCache(maxsize=10, ttu=FakeTTU(ttl=10), timer=FakeTimer())
        cache[1] = 100
        self.assertEqual(100, cache[1])
        cache.timer._time = 5
        cache[1] = 200
        self.assertEqual(200, cache[1])
        self.assertIn(1, cache)

    def test_setitem_with_large_ttl(self):
        """Test behavior with large TTL."""
        cache = TLRUCache(maxsize=10, ttu=FakeTTU(ttl=1000), timer=FakeTimer())
        cache[1] = 1
        self.assertEqual(1, cache[1])
        cache.timer._time = 500
        self.assertEqual(1, cache[1])

    def test_setitem_multiple_updates(self):
        """Test multiple updates to the same key."""
        cache = TLRUCache(maxsize=10, ttu=FakeTTU(ttl=10), timer=FakeTimer())
        cache[1] = 1
        self.assertEqual(1, cache[1])
        cache.timer._time = 5
        cache[1] = 2
        self.assertEqual(2, cache[1])
        cache[1] = 3
        self.assertEqual(3, cache[1])
        cache[1] = 4
        self.assertEqual(4, cache[1])

    def test_setitem_lru_behavior(self):
        """Test LRU behavior with time awareness."""
        cache = TLRUCache(maxsize=3, ttu=FakeTTU(ttl=10), timer=FakeTimer())
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        self.assertEqual(3, len(cache))
        cache.timer._time = 5
        cache[4] = 4
        self.assertEqual(3, len(cache))
        with self.assertRaises(KeyError):
            cache[1]
if __name__ == '__main__':
    unittest.main()
