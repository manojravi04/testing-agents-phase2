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

    def test_empty_cache_iter(self):
        """Empty cache should yield no keys."""
        cache = TTLCache(maxsize=5, ttl=10, timer=FakeTimer(0))
        result = list(cache)
        self.assertEqual(result, [])

    def test_all_items_within_ttl(self):
        """All items within TTL should be yielded in order."""
        cache = TTLCache(maxsize=5, ttl=100, timer=FakeTimer(0))
        cache['first'] = 1
        cache['second'] = 2
        cache['third'] = 3
        result = list(cache)
        self.assertEqual(result, ['first', 'second', 'third'])

    def test_single_item_valid(self):
        """Single valid item should be yielded."""
        cache = TTLCache(maxsize=1, ttl=100, timer=FakeTimer(0))
        cache['only'] = 1
        result = list(cache)
        self.assertEqual(result, ['only'])

    def test_iter_after_addition(self):
        """Newly added items should appear in iteration."""
        cache = TTLCache(maxsize=5, ttl=100, timer=FakeTimer(0))
        cache['initial'] = 1
        result1 = list(cache)
        self.assertEqual(result1, ['initial'])
        cache['new'] = 2
        result2 = list(cache)
        self.assertEqual(result2, ['initial', 'new'])

    def test_iter_after_deletion(self):
        """Deleted items should not appear in iteration."""
        cache = TTLCache(maxsize=5, ttl=100, timer=FakeTimer(0))
        cache['a'] = 1
        cache['b'] = 2
        cache['c'] = 3
        result_before = list(cache)
        self.assertEqual(result_before, ['a', 'b', 'c'])
        del cache['b']
        result_after = list(cache)
        self.assertEqual(result_after, ['a', 'c'])

    def test_large_cache_iteration(self):
        """Large cache should iterate through all valid items."""
        cache = TTLCache(maxsize=10, ttl=100, timer=FakeTimer(0))
        for i in range(10):
            cache[f'item{i}'] = i
        result = list(cache)
        self.assertEqual(len(result), 10)
        self.assertEqual(result, ['item0', 'item1', 'item2', 'item3', 'item4', 'item5', 'item6', 'item7', 'item8', 'item9'])

    def test_cache_with_zero_ttl(self):
        """Items with zero TTL should be immediately expired."""
        cache = TTLCache(maxsize=5, ttl=0, timer=FakeTimer(0))
        cache['item'] = 1
        result = list(cache)
        self.assertEqual(result, [])

    def test_cache_with_infinity_ttl(self):
        """Items with infinite TTL should never expire."""
        import math
        cache = TTLCache(maxsize=5, ttl=math.inf, timer=FakeTimer(1000))
        cache['item'] = 1
        result = list(cache)
        self.assertEqual(result, ['item'])
