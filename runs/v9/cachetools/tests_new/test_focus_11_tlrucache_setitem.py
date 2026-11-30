import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer that returns a fixed value."""

    def __init__(self, start=0):
        self._start = start
        self._count = 0

    def __enter__(self):
        return self._start + self._count

    def __exit__(self, *args):
        pass

    def __call__(self):
        self._count += 1
        return self._start + self._count

class TLRUTestCache(TLRUCache):
    """TLRUCache with infinite TTU for testing."""

    def default_ttu(self, _key, _value, _time):
        return float('inf')

    def __init__(self, maxsize, **kwargs):
        TLRUCache.__init__(self, maxsize, ttu=self.default_ttu, **kwargs)

class TLRUCacheSetItemTest(unittest.TestCase):
    """Test TLRUCache.__setitem__ specifically."""

    def test_setitem_replaces_existing_key(self):
        """Setting same key should replace value and update expiry."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=FakeTimer(0))
        cache[1] = 1
        cache.timer._start = 5
        cache[1] = 2
        self.assertEqual(2, cache[1])

    def test_setitem_respects_maxsize(self):
        """Cache should respect maxsize limit."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: float('inf'), timer=FakeTimer(0))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        self.assertNotIn(1, cache)
        self.assertIn(2, cache)
        self.assertIn(3, cache)
        self.assertEqual(2, len(cache))

    def test_setitem_empty_cache(self):
        """Setting item in empty cache should work."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: float('inf'), timer=FakeTimer(0))
        cache[1] = 1
        self.assertEqual(1, cache[1])
        self.assertEqual(1, len(cache))

    def test_setitem_single_item(self):
        """Setting single item should work correctly."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: float('inf'), timer=FakeTimer(0))
        cache[1] = 100
        self.assertEqual(100, cache[1])
        self.assertEqual(1, len(cache))

    def test_setitem_multiple_items(self):
        """Setting multiple items should maintain correct order."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: float('inf'), timer=FakeTimer(0))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        cache[4] = 4
        cache[5] = 5
        for i in range(1, 6):
            self.assertEqual(i, cache[i])
        self.assertEqual(5, len(cache))
if __name__ == '__main__':
    unittest.main()
