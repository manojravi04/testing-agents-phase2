import math
import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing that supports context manager protocol."""

    def __init__(self, initial=0):
        self._time = initial

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def __call__(self):
        return self._time

    def __iter__(self):
        return self

    def __next__(self):
        self._time += 1
        raise StopIteration

class FakeTimerIncrementing:
    """Fake timer that increments on each call."""

    def __init__(self, initial=0):
        self._time = initial

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def __call__(self):
        result = self._time
        self._time += 1
        return result

    def __iter__(self):
        return self

    def __next__(self):
        self._time += 1
        raise StopIteration

class TLRUTestCache(TLRUCache):
    """Test cache with infinite TTL for simplicity."""

    def default_ttu(self, key, value, time):
        return float('inf')

    def __init__(self, maxsize, timer=None, **kwargs):
        if timer is None:
            timer = FakeTimer()
        super().__init__(maxsize, ttu=self.default_ttu, timer=timer, **kwargs)

class TLRUCachePopItemTest(unittest.TestCase):
    """Tests for TLRUCache.popitem method."""

    def test_popitem_returns_lru_item(self):
        """Test that popitem returns the least recently used item."""
        cache = TLRUTestCache(maxsize=3)
        cache[1] = 'first'
        cache[2] = 'second'
        cache[3] = 'third'
        key, value = cache.popitem()
        self.assertEqual(key, 1)
        self.assertEqual(value, 'first')

    def test_popitem_removes_item_from_cache(self):
        """Test that popitem actually removes the item from the cache."""
        cache = TLRUTestCache(maxsize=2)
        cache[1] = 'value1'
        cache[2] = 'value2'
        cache.popitem()
        self.assertEqual(len(cache), 1)
        self.assertIn(2, cache)

    def test_popitem_with_single_item(self):
        """Test popitem with exactly one item in cache."""
        cache = TLRUTestCache(maxsize=1)
        cache[1] = 'only_item'
        key, value = cache.popitem()
        self.assertEqual(key, 1)
        self.assertEqual(value, 'only_item')
        self.assertEqual(len(cache), 0)

    def test_popitem_after_multiple_operations(self):
        """Test popitem behavior after multiple add/remove operations."""
        cache = TLRUTestCache(maxsize=4)
        cache[1] = 'a'
        cache[2] = 'b'
        cache[3] = 'c'
        cache[4] = 'd'
        for expected_key in [1, 2, 3, 4]:
            key, value = cache.popitem()
            self.assertEqual(key, expected_key)
            self.assertEqual(value, chr(ord('a') + expected_key - 1))

    def test_popitem_with_zero_maxsize(self):
        """Test popitem on cache with maxsize of 0 (should be empty)."""
        cache = TLRUTestCache(maxsize=0)
        with self.assertRaises(KeyError):
            cache.popitem()

    def test_popitem_preserves_order_lru(self):
        """Test that popitem correctly identifies LRU after various operations."""
        cache = TLRUTestCache(maxsize=3)
        cache[1] = 'one'
        cache[2] = 'two'
        cache[3] = 'three'
        key1, _ = cache.popitem()
        self.assertEqual(key1, 1)
        key2, _ = cache.popitem()
        self.assertEqual(key2, 2)
        key3, _ = cache.popitem()
        self.assertEqual(key3, 3)
if __name__ == '__main__':
    unittest.main()
