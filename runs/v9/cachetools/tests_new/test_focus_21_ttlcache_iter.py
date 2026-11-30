import unittest
from cachetools import TTLCache

class FakeTimer:
    """Fake timer that returns a fixed value when called."""

    def __init__(self, value=0):
        self.value = value

    def __call__(self):
        return self.value

    def __enter__(self):
        return self.value

    def __exit__(self, *args):
        pass

class TestTTLCacheIter(unittest.TestCase):
    """Test TTLCache.__iter__ behavior."""

    def test_empty_cache(self):
        """Empty cache should return empty iterator."""
        cache = TTLCache(maxsize=3, ttl=10, timer=FakeTimer())
        result = list(cache)
        self.assertEqual(result, [])

    def test_all_items_valid(self):
        """All items within TTL should be yielded."""
        cache = TTLCache(maxsize=3, ttl=10, timer=FakeTimer(0))
        cache['a'] = 1
        cache['b'] = 2
        cache['c'] = 3
        result = list(cache)
        self.assertEqual(result, ['a', 'b', 'c'])

    def test_single_valid_item(self):
        """Single valid item should be yielded."""
        cache = TTLCache(maxsize=1, ttl=10, timer=FakeTimer(5))
        cache['x'] = 100
        result = list(cache)
        self.assertEqual(result, ['x'])

    def test_iteration_preserves_order(self):
        """Iteration should preserve insertion order."""
        cache = TTLCache(maxsize=5, ttl=100, timer=FakeTimer(0))
        cache['first'] = 1
        cache['second'] = 2
        cache['third'] = 3
        result = list(cache)
        self.assertEqual(result, ['first', 'second', 'third'])
if __name__ == '__main__':
    unittest.main()
