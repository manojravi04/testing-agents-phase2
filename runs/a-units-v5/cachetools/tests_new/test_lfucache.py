import unittest
from cachetools import LFUCache


class LFUCacheTest(unittest.TestCase):
    Cache = LFUCache






    def test_lfu_popitem_after_get_returns_correct(self):
        """After getting an item, it should have higher counter."""
        cache = LFUCache(maxsize=3)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        cache[1]  # Get item 1
        result = cache.popitem()
        self.assertNotIn(result[0], [1])

    def test_lfu_popitem_after_multiple_gets(self):
        """After multiple gets, least frequent should still be returned."""
        cache = LFUCache(maxsize=3)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        cache[1]  # Get item 1
        cache[1]  # Get item 1 again
        result = cache.popitem()
        self.assertNotIn(result[0], [1])












if __name__ == '__main__':
    unittest.main()
