import unittest
from cachetools import LRUCache

class TestLRUCachePopitem(unittest.TestCase):

    def test_popitem_returns_lru_item(self):
        """Test that popitem returns the least recently used item."""
        cache = LRUCache(maxsize=3)
        cache[1] = 'a'
        cache[2] = 'b'
        cache[3] = 'c'
        key, value = cache.popitem()
        self.assertEqual(key, 1)
        self.assertEqual(value, 'a')

    def test_popitem_empty_cache(self):
        """Test that popitem raises KeyError when cache is empty."""
        cache = LRUCache(maxsize=3)
        with self.assertRaises(KeyError):
            cache.popitem()

    def test_popitem_multiple_items(self):
        """Test multiple popitem calls to verify LRU ordering."""
        cache = LRUCache(maxsize=5)
        cache['a'] = 1
        cache['b'] = 2
        cache['c'] = 3
        cache['d'] = 4
        cache['e'] = 5
        self.assertEqual(cache.popitem(), ('a', 1))
        self.assertEqual(cache.popitem(), ('b', 2))
        self.assertEqual(cache.popitem(), ('c', 3))
        self.assertEqual(cache.popitem(), ('d', 4))
        self.assertEqual(cache.popitem(), ('e', 5))

    def test_popitem_single_item_cache(self):
        """Test popitem with exactly one item in cache."""
        cache = LRUCache(maxsize=1)
        cache['x'] = 'x_value'
        key, value = cache.popitem()
        self.assertEqual(key, 'x')
        self.assertEqual(value, 'x_value')

    def test_popitem_after_eviction(self):
        """Test popitem after cache has been full and items evicted."""
        cache = LRUCache(maxsize=2)
        cache[1] = 'one'
        cache[2] = 'two'
        cache[3] = 'three'
        key, value = cache.popitem()
        self.assertEqual(key, 2)
        self.assertEqual(value, 'two')

    def test_popitem_with_different_key_types(self):
        """Test popitem with various key types."""
        cache = LRUCache(maxsize=3)
        cache[1] = 'int_key'
        cache['string'] = 'string_key'
        cache[3.14] = 'float_key'
        self.assertEqual(cache.popitem(), (1, 'int_key'))
        self.assertEqual(cache.popitem(), ('string', 'string_key'))
        self.assertEqual(cache.popitem(), (3.14, 'float_key'))
if __name__ == '__main__':
    unittest.main()
