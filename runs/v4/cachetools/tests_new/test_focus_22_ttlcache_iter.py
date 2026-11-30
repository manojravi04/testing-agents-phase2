import unittest
from cachetools import TTLCache

class Timer:
    """Fake timer for testing."""

    def __init__(self, start=0):
        self._time = start

    def __call__(self):
        """Make Timer callable to return current time."""
        return self._time

    def __enter__(self):
        return self._time

    def __exit__(self, *args):
        pass

    def advance(self, delta):
        self._time += delta

class TestTTLCacheIter(unittest.TestCase):

    def test_empty_cache(self):
        """Empty cache should return empty iterator."""
        cache = TTLCache(maxsize=2, ttl=1, timer=Timer())
        items = list(cache)
        self.assertEqual(items, [])

    def test_cache_with_valid_items(self):
        """Cache with items within TTL should yield all keys."""
        cache = TTLCache(maxsize=2, ttl=1, timer=Timer())
        cache[1] = 'a'
        cache[2] = 'b'
        items = list(cache)
        self.assertEqual(len(items), 2)
        self.assertIn(1, items)
        self.assertIn(2, items)

    def test_cache_single_item_valid(self):
        """Single valid item should be yielded."""
        cache = TTLCache(maxsize=1, ttl=1, timer=Timer())
        cache[1] = 'a'
        items = list(cache)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0], 1)
if __name__ == '__main__':
    unittest.main()
