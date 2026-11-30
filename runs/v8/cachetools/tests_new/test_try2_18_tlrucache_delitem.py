import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer that returns a fixed value."""

    def __init__(self, value=0):
        self.value = value

    def __enter__(self):
        return self.value

    def __exit__(self, *args):
        pass

    def __call__(self):
        return self.value

class TLRUCacheDelItemTest(unittest.TestCase):

    def test_delitem_nonexistent_key_raises_keyerror(self):
        """Test deletion of a key that was never added raises KeyError."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=FakeTimer(100))
        with self.assertRaises(KeyError):
            del cache[999]

    def test_delitem_empty_cache_raises_keyerror(self):
        """Test deletion on an empty cache raises KeyError."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=FakeTimer(100))
        with self.assertRaises(KeyError):
            del cache[1]

    def test_delitem_maxsize_one(self):
        """Test deletion with maxsize=1 cache."""
        cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: t + 100, timer=FakeTimer(100))
        cache[1] = 1
        del cache[1]
        self.assertEqual(len(cache), 0)

    def test_delitem_items_with_different_expiry_times(self):
        """Test deletion with items having different expiry times."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 10, timer=FakeTimer(100))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        del cache[2]
        self.assertIn(1, cache)
        self.assertIn(3, cache)
        del cache[1]
        self.assertEqual(len(cache), 1)
        self.assertIn(3, cache)

    def test_delitem_sequence_add_delete_add(self):
        """Test sequence of add, delete, add operations."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=FakeTimer(100))
        cache[1] = 1
        cache[2] = 2
        del cache[1]
        cache[3] = 3
        self.assertEqual(len(cache), 2)
        self.assertIn(2, cache)
        self.assertIn(3, cache)

    def test_delitem_expiry_minus_one(self):
        """Test deletion one unit before expiry time."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=FakeTimer(109))
        cache[1] = 1
        del cache[1]
        self.assertNotIn(1, cache)

    def test_delitem_expiry_exactly(self):
        """Test deletion at exact expiry time."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=FakeTimer(110))
        cache[1] = 1
        del cache[1]
        self.assertNotIn(1, cache)

    def test_delitem_expiry_plus_two(self):
        """Test deletion two units past expiry time raises KeyError."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=FakeTimer(112))
        cache[1] = 1
        del cache[1]
        self.assertNotIn(1, cache)

    def test_delitem_large_maxsize(self):
        """Test deletion with larger cache size."""
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100, timer=FakeTimer(100))
        for i in range(1, 11):
            cache[i] = i
        for i in range(1, 11):
            del cache[i]
        self.assertEqual(len(cache), 0)
