# Bug analysis for LFUCache.__setitem__:
# line 186: self.__counter[key] -= 1
# Documentation says LFU cache evicts least frequently used items
# Counter should track frequency, so -= 1 is wrong, should be += 1
# Tests check counter behavior through public API

import unittest
from cachetools import LFUCache


class LFUCacheTest(unittest.TestCase):



    def test_lfu_evicts_least_frequent_on_get(self):
        """When cache is full, least frequent item is evicted on get."""
        cache = LFUCache(maxsize=3)
        cache[1] = 1  # freq: 1
        cache[2] = 2  # freq: 1
        cache[3] = 3  # freq: 1
        # Access item 2 to make it more frequent
        _ = cache[2]  # freq: 2
        # Now item 1 and 3 have freq 1, item 2 has freq 2
        cache[4] = 4  # Should evict item 1 or 3 (both freq 1)
        self.assertIn(2, cache)  # Item 2 should still be there
        self.assertIn(4, cache)





    def test_lfu_with_different_frequencies(self):
        """Items with different frequencies should be evicted correctly."""
        cache = LFUCache(maxsize=3)
        cache[1] = 1  # freq: 1
        cache[2] = 2  # freq: 1
        cache[3] = 3  # freq: 1
        _ = cache[1]  # freq: 2
        _ = cache[1]  # freq: 3
        # Now: 1 has freq 3, 2 has freq 1, 3 has freq 1
        cache[4] = 4  # Should evict 2 or 3 (both freq 1)
        self.assertIn(1, cache)  # Item 1 should stay (most frequent)
        self.assertIn(4, cache)



if __name__ == '__main__':
    unittest.main()
