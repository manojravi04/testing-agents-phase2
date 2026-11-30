import unittest
import cachetools
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing."""

    def __init__(self, start=0):
        self.value = start

    def __call__(self):
        return self.value

class TLRUCacheContainsEdgeTests(unittest.TestCase):
    """Tests for TLRUCache.__contains__ edge cases not covered by existing tests."""

    def test_contains_multiple_accesses_same_key(self):
        """Multiple __contains__ checks on same key should be consistent."""
        timer = FakeTimer()
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 1, timer=timer)
        cache[1] = 1
        timer.value = 0
        self.assertTrue(cache[1])
        self.assertTrue(cache[1])
        self.assertTrue(cache[1])

class TLRUCacheContainsInteractionTests(unittest.TestCase):
    """Tests for __contains__ interactions with other cache operations."""

    def test_contains_then_get(self):
        """__contains__ followed by get should work."""
        timer = FakeTimer()
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 1, timer=timer)
        cache[1] = 100
        timer.value = 0
        self.assertTrue(cache[1])
        value = cache[1]
        self.assertEqual(value, 100)

    def test_contains_then_set(self):
        """__contains__ followed by set should work."""
        timer = FakeTimer()
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 1, timer=timer)
        cache[1] = 1
        self.assertTrue(cache[1])
        cache[1] = 2
        self.assertTrue(cache[1])
        self.assertEqual(cache[1], 2)

    def test_contains_with_update(self):
        """__contains__ should work after cache update."""
        timer = FakeTimer()
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 1, timer=timer)
        cache[1] = 1
        cache[2] = 2
        timer.value = 0
        self.assertTrue(cache[1])
        self.assertTrue(cache[2])
if __name__ == '__main__':
    unittest.main()
