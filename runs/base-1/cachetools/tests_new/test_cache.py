"""Test Cache base class."""

import unittest
from cachetools import Cache


class TestCache(unittest.TestCase):
    def test_maxsize_zero(self):
        """Cache with maxsize=0 should not store any items."""
        cache = Cache(maxsize=0)
        self.assertEqual(0, len(cache))
        
        # Any item should be rejected
        with self.assertRaises(ValueError):
            cache[1] = 1
        
        # But we can still delete from empty cache? No, should raise
        with self.assertRaises(KeyError):
            del cache[1]
        
        # popitem should raise on empty cache
        with self.assertRaises(KeyError):
            cache.popitem()

    def test_maxsize_one(self):
        """Cache with maxsize=1 should store exactly one item."""
        cache = Cache(maxsize=1)
        cache[1] = 1
        self.assertEqual(1, len(cache))
        self.assertEqual(1, cache[1])
        
        # Adding another item should evict the first
        cache[2] = 2
        self.assertEqual(1, len(cache))
        self.assertEqual(2, cache[2])
        self.assertNotIn(1, cache)

    def test_getsizeof_zero(self):
        """getsizeof(0) should return 1 (default)."""
        cache = Cache(maxsize=1)
        self.assertEqual(1, cache.getsizeof(0))

    def test_getsizeof_empty_string(self):
        """getsizeof("") should return 1 (default)."""
        cache = Cache(maxsize=1)
        self.assertEqual(1, cache.getsizeof(""))

    def test_getsizeof_empty_list(self):
        """getsizeof([]) should return 1 (default)."""
        cache = Cache(maxsize=1)
        self.assertEqual(1, cache.getsizeof([]))

    def test_getsizeof_empty_dict(self):
        """getsizeof({}) should return 1 (default)."""
        cache = Cache(maxsize=1)
        self.assertEqual(1, cache.getsizeof({}))

    def test_getsizeof_empty_tuple(self):
        """getsizeof(()) should return 1 (default)."""
        cache = Cache(maxsize=1)
        self.assertEqual(1, cache.getsizeof(()))

    def test_getsizeof_empty_set(self):
        """getsizeof(set()) should return 1 (default)."""
        cache = Cache(maxsize=1)
        self.assertEqual(1, cache.getsizeof(set()))

    def test_getsizeof_none(self):
        """getsizeof(None) should return 1 (default)."""
        cache = Cache(maxsize=1)
        self.assertEqual(1, cache.getsizeof(None))

    def test_getsizeof_custom(self):
        """Custom getsizeof should be used."""
        cache = Cache(maxsize=3, getsizeof=lambda x: x)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        self.assertEqual(3, len(cache))
        self.assertEqual(3, cache.currsize)

        # Adding a value of size 4 should evict items
        with self.assertRaises(ValueError):
            cache[4] = 4
        
        # Adding a value of size 5 should evict items
        with self.assertRaises(ValueError):
            cache[5] = 5

    def test_getsizeof_large_value(self):
        """Value larger than maxsize should raise ValueError."""
        cache = Cache(maxsize=1)
        with self.assertRaises(ValueError):
            cache[1] = 100

    def test_setdefault_existing(self):
        """setdefault on existing key should not change value."""
        cache = Cache(maxsize=2)
        cache[1] = 1
        result = cache.setdefault(1, 2)
        self.assertEqual(1, result)
        self.assertEqual(1, cache[1])

    def test_setdefault_new(self):
        """setdefault on new key should set and return default."""
        cache = Cache(maxsize=2)
        result = cache.setdefault(1, 1)
        self.assertEqual(1, result)
        self.assertEqual(1, cache[1])

    def test_iter_empty(self):
        """Iteration over empty cache should yield nothing."""
        cache = Cache(maxsize=1)
        items = list(cache)
        self.assertEqual(0, len(items))

    def test_iter_order(self):
        """Iteration order should match insertion order."""
        cache = Cache(maxsize=10)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        items = list(cache)
        self.assertEqual([1, 2, 3], items)

    def test_len_empty(self):
        """len of empty cache should be 0."""
        cache = Cache(maxsize=1)
        self.assertEqual(0, len(cache))

    def test_repr(self):
        """repr should show correct data, maxsize, currsize."""
        cache = Cache(maxsize=2)
        cache[1] = 1
        cache[2] = 2
        repr_str = repr(cache)
        self.assertIn("Cache", repr_str)
        self.assertIn("maxsize=2", repr_str)
        self.assertIn("currsize=2", repr_str)

    def test_contains_missing(self):
        """Missing key should not be in cache."""
        cache = Cache(maxsize=1)
        self.assertNotIn(1, cache)

    def test_contains_existing(self):
        """Existing key should be in cache."""
        cache = Cache(maxsize=1)
        cache[1] = 1
        self.assertIn(1, cache)

    def test_pop_with_default(self):
        """pop with default on missing key should return default."""
        cache = Cache(maxsize=1)
        result = cache.pop(1, "default")
        self.assertEqual("default", result)

    def test_pop_with_default_none(self):
        """pop with default=None on missing key should return None."""
        cache = Cache(maxsize=1)
        result = cache.pop(1, None)
        self.assertIsNone(result)

    def test_pop_missing_no_default(self):
        """pop without default on missing key should raise KeyError."""
        cache = Cache(maxsize=1)
        with self.assertRaises(KeyError):
            cache.pop(1)

    def test_pop_existing(self):
        """pop on existing key should return and remove value."""
        cache = Cache(maxsize=1)
        cache[1] = 1
        result = cache.pop(1)
        self.assertEqual(1, result)
        self.assertNotIn(1, cache)

    def test_popitem_returns_tuple(self):
        """popitem should return (key, value) tuple."""
        cache = Cache(maxsize=1)
        cache[1] = 1
        result = cache.popitem()
        self.assertIsInstance(result, tuple)
        self.assertEqual(2, len(result))

    def test_popitem_exception(self):
        """popitem on empty cache should raise KeyError."""
        cache = Cache(maxsize=1)
        with self.assertRaises(KeyError):
            cache.popitem()
