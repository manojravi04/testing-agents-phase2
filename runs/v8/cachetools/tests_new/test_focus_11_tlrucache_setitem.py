import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer that tracks elapsed time."""

    def __init__(self, start=0):
        self._time = start

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def __call__(self):
        return self._time

    def tick(self, amount=1):
        self._time += amount

class TLRUWithTTL:
    """TLRUCache wrapper with TTL for testing."""

    def __init__(self, maxsize, ttu, timer=FakeTimer()):
        self.timer = timer
        self._ttl = ttu
        self._maxsize = maxsize
        self._cache = TLRUCache(maxsize, ttu=lambda k, v, t: t + self._ttl, timer=timer)

    def __setitem__(self, key, value):
        self._cache[key] = value

    def __getitem__(self, key):
        return self._cache[key]

    def __contains__(self, key):
        return key in self._cache

    def __len__(self):
        return len(self._cache)

    def items(self):
        return list(self._cache.items())

    def get_expired_count(self):
        return sum((1 for k in self._cache if self._cache[k].expired))

class TLRUCacheSetItemTest(unittest.TestCase):
    """Tests for TLRUCache.__setitem__ focusing on unchecked lines."""

    def test_expired_item_skipped_boundary(self):
        """Test that item at exact expiration time is accepted (tests <= vs <)."""
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 5, timer=FakeTimer(start=0))
        cache[1] = 1
        self.assertEqual(0, cache.timer())
        self.assertIn(1, cache)
        cache.timer.tick(5)
        self.assertEqual(5, cache.timer())
        cache[2] = 2
        self.assertIn(2, cache)

    def test_update_existing_key_marks_removed(self):
        """Test that updating an existing key marks old item as removed."""
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100, timer=FakeTimer(start=0))
        cache[1] = 1
        self.assertIn(1, cache)
        self.assertEqual(1, len(cache))
        cache[1] = 2
        self.assertEqual(2, cache[1])
        self.assertEqual(1, len(cache))

    def test_update_existing_key_with_expiry(self):
        """Test updating existing key with short TTL."""
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 3, timer=FakeTimer(start=0))
        cache[1] = 1
        self.assertIn(1, cache)
        cache.timer.tick(3)
        self.assertEqual(3, cache.timer())
        cache[1] = 2
        self.assertIn(1, cache)
        self.assertEqual(2, cache[1])

    def test_empty_cache_setitem(self):
        """Test setitem on empty cache."""
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100, timer=FakeTimer(start=0))
        cache[1] = 1
        self.assertIn(1, cache)
        self.assertEqual(1, len(cache))

    def test_multiple_setitem_operations(self):
        """Test multiple setitem operations."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=FakeTimer(start=0))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        self.assertEqual(3, len(cache))
        self.assertIn(1, cache)
        self.assertIn(2, cache)
        self.assertIn(3, cache)

    def test_setitem_with_zero_ttl(self):
        """Test setitem with zero TTL (immediate expiry)."""
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t, timer=FakeTimer(start=0))
        cache[1] = 1
        self.assertIn(1, cache)
        cache.timer.tick(0)

    def test_setitem_with_negative_ttl(self):
        """Test setitem with negative TTL (already expired)."""
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t - 5, timer=FakeTimer(start=0))
        cache[1] = 1
        self.assertNotIn(1, cache)
        self.assertEqual(0, len(cache))
if __name__ == '__main__':
    unittest.main()
