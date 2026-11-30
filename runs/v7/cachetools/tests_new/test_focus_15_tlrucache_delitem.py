import unittest
import math
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing."""

    def __init__(self, start=0):
        self._time = start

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

class TLRUTestCache(TLRUCache):

    def default_ttu(_key, _value, _time):
        return 100

    def __init__(self, maxsize, ttu=default_ttu, **kwargs):
        TLRUCache.__init__(self, maxsize, ttu, timer=FakeTimer(), **kwargs)

class TLRUCacheDelItemTest(unittest.TestCase):
    Cache = TLRUTestCache

    def test_delitem_valid_before_expiration(self):
        """Test deleting an item before it expires."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: 100, timer=FakeTimer())
        cache[1] = 100
        del cache[1]
        self.assertNotIn(1, cache)

    def test_delitem_missing_key(self):
        """Test deleting a key that was never added."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: 100, timer=FakeTimer())
        with self.assertRaises(KeyError):
            del cache[1]

    def test_delitem_empty_cache(self):
        """Test deleting from an empty cache."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: 100, timer=FakeTimer())
        with self.assertRaises(KeyError):
            del cache[1]

    def test_delitem_multiple_items(self):
        """Test deleting from a cache with multiple items."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: 100, timer=FakeTimer())
        cache[1] = 100
        cache[2] = 200
        cache[3] = 300
        del cache[1]
        del cache[2]
        del cache[3]
        self.assertEqual(len(cache), 0)

    def test_delitem_remaining_items_after_deletion(self):
        """Test that remaining items are still accessible after deletion."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: 100, timer=FakeTimer())
        cache[1] = 100
        cache[2] = 200
        del cache[1]
        self.assertEqual(cache[2], 200)
        self.assertIn(2, cache)

    def test_delitem_with_maxsize_reached(self):
        """Test deletion when cache is at maxsize."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: 100, timer=FakeTimer())
        cache[1] = 100
        cache[2] = 200
        del cache[1]
        self.assertIn(2, cache)
        self.assertNotIn(1, cache)
