import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing."""

    def __init__(self, start=0):
        self._time = start

    def __enter__(self):
        return self._time

    def __exit__(self, *args):
        pass

    def __call__(self):
        return self._time

    def increment(self, delta):
        self._time += delta

class TLRUTestCache(TLRUCache):
    """Test cache with fixed TTL for predictable tests."""

    def default_ttu(self, _key, _value, _time):
        return 10

    def __init__(self, maxsize, ttu=None, **kwargs):
        if ttu is None:
            ttu = self.default_ttu
        TLRUCache.__init__(self, maxsize, ttu, timer=FakeTimer(), **kwargs)

class TLRUCacheDelItemTest(unittest.TestCase):
    """Tests for TLRUCache.__delitem__ method."""

    def test_delitem_valid_item(self):
        """Test deleting a valid (non-expired) item succeeds."""
        cache = TLRUTestCache(maxsize=10)
        cache[1] = 100
        del cache[1]
        self.assertNotIn(1, cache)
        self.assertEqual(list(cache.keys()), [])

    def test_delitem_key_not_found(self):
        """Test deleting a key that doesn't exist raises KeyError."""
        cache = TLRUTestCache(maxsize=10)
        with self.assertRaises(KeyError):
            del cache[999]

    def test_delitem_multiple_items(self):
        """Test deleting multiple items in sequence."""
        cache = TLRUTestCache(maxsize=10)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        del cache[2]
        self.assertIn(1, cache)
        self.assertNotIn(2, cache)
        self.assertIn(3, cache)
        del cache[1]
        del cache[3]
        self.assertEqual(list(cache.keys()), [])
if __name__ == '__main__':
    unittest.main()
