import unittest
import math
from cachetools import TTLCache

class FakeTimer:
    """A fake timer that returns a fixed value and supports context manager protocol."""

    def __init__(self, start=0):
        self._time = start

    def __call__(self):
        return self._time

    def __enter__(self):
        return self._time

    def __exit__(self, *args):
        pass

    def advance(self, seconds):
        self._time += seconds

class TestTTLCacheSetItem(unittest.TestCase):
    """Tests for TTLCache.__setitem__ focusing on unchecked lines."""

    def test_setitem_basic(self):
        """Test basic item setting works."""
        cache = TTLCache(maxsize=10, ttl=10, timer=FakeTimer())
        cache['a'] = 1
        self.assertEqual(cache['a'], 1)
        self.assertEqual(len(cache), 1)

    def test_setitem_expires_correctly(self):
        """Test that expires is set to time + ttl (line 432)."""
        cache = TTLCache(maxsize=10, ttl=5, timer=FakeTimer())
        with cache.timer as time:
            cache['a'] = 1
        self.assertEqual(cache._TTLCache__links['a'].expires, time + 5)

    def test_setitem_lru_order(self):
        """Test that new items become most recently used."""
        cache = TTLCache(maxsize=3, ttl=math.inf, timer=FakeTimer())
        cache['a'] = 1
        cache['b'] = 2
        cache['c'] = 3
        self.assertEqual(len(cache), 3)

    def test_setitem_maxsize_removal(self):
        """Test that items are evicted when maxsize is reached."""
        cache = TTLCache(maxsize=2, ttl=math.inf, timer=FakeTimer())
        cache['a'] = 1
        cache['b'] = 2
        cache['c'] = 3
        self.assertNotIn('a', cache)
        self.assertIn('b', cache)
        self.assertIn('c', cache)
        self.assertEqual(len(cache), 2)

    def test_setitem_overwrite_existing(self):
        """Test that existing items are updated."""
        cache = TTLCache(maxsize=10, ttl=10, timer=FakeTimer())
        cache['a'] = 1
        cache['a'] = 2
        self.assertEqual(cache['a'], 2)
        self.assertEqual(len(cache), 1)

    def test_setitem_with_zero_ttl(self):
        """Test that items with zero ttl expire immediately."""
        cache = TTLCache(maxsize=10, ttl=0, timer=FakeTimer())
        cache['a'] = 1
        self.assertNotIn('a', cache)

    def test_setitem_with_one_item(self):
        """Test cache with exactly one item."""
        cache = TTLCache(maxsize=1, ttl=10, timer=FakeTimer())
        cache['a'] = 1
        self.assertEqual(len(cache), 1)
        self.assertEqual(cache['a'], 1)

    def test_setitem_with_empty_cache(self):
        """Test setting first item in empty cache."""
        cache = TTLCache(maxsize=5, ttl=10, timer=FakeTimer())
        cache['a'] = 1
        self.assertEqual(len(cache), 1)
        self.assertIn('a', cache)
if __name__ == '__main__':
    unittest.main()
