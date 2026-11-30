import unittest
import cachetools
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing."""

    def __init__(self, start=0):
        self.value = start

    def __call__(self):
        return self.value

class TLRUCacheContainsTest(unittest.TestCase):

    def test_valid_key_returns_true(self):
        """Key within TTU should return True."""
        timer = FakeTimer()
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 1, timer=timer)
        cache[1] = 1
        self.assertTrue(cache[1])

    def test_key_just_before_expiration(self):
        """Key just before expiration should return True."""
        timer = FakeTimer()
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 1, timer=timer)
        cache[1] = 1
        timer.value = 0
        self.assertTrue(cache[1])

    def test_contains_does_not_affect_cache_state(self):
        """__contains__ should not modify cache state or order."""
        timer = FakeTimer()
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 1, timer=timer)
        cache[1] = 1
        cache[2] = 2
        timer.value = 0
        self.assertTrue(cache[1])
        self.assertTrue(cache[2])
        self.assertEqual(list(cache), [1, 2])

    def test_contains_preserves_items_order(self):
        """__contains__ should not change the order of items."""
        timer = FakeTimer()
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 1, timer=timer)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        _ = cache[3]
        _ = cache[1]
        self.assertEqual(list(cache), [1, 2, 3])
if __name__ == '__main__':
    unittest.main()
