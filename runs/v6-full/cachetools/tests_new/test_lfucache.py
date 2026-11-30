"""Tests for LFUCache to detect bugs in counter operations.

Bugs to detect:
- Line 181 (__getitem__): self.__counter[key] += 1 should increment frequency on access
- Line 186 (__setitem__): self.__counter[key] -= 1 should reset frequency on set

Expected behavior per LFU cache:
- New items start with frequency 1
- Accessing an item increments its frequency
- Eviction removes the item with lowest frequency
- popitem() should remove the least frequently used item
"""

from cachetools import LFUCache
import unittest


class LFUCacheTest(unittest.TestCase):
    Cache = LFUCache

    def test_lfu_access_increments_frequency(self):
        """Accessing an item should increment its frequency."""
        cache = LFUCache(maxsize=3)
        cache[1] = 1  # frequency = 1
        cache[2] = 2  # frequency = 1
        cache[3] = 3  # frequency = 1
        
        # Access item 1, should increment its frequency to 2
        _ = cache[1]
        
        # Now item 1 has higher frequency than 2 and 3
        # popitem() should remove one of 2 or 3, not 1
        key, _ = cache.popitem()
        self.assertNotEqual(key, 1, 
            "popitem() should remove least frequently used item, "
            "not the one that was just accessed")


    def test_lfu_multiple_accesses(self):
        """Multiple accesses should increment frequency appropriately."""
        cache = LFUCache(maxsize=3)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        
        # Access item 1 three times
        _ = cache[1]
        _ = cache[1]
        _ = cache[1]
        
        # Item 1 should have highest frequency
        # popitem() should remove one of 2 or 3
        key, _ = cache.popitem()
        self.assertNotEqual(key, 1)


        # All are equally frequent, so any is acceptable




    def test_lfu_eviction_order_with_mixed_frequencies(self):
        """Eviction should follow LFU order with mixed frequencies."""
        cache = LFUCache(maxsize=3)
        cache[1] = 1  # freq = 1
        cache[2] = 2  # freq = 1
        cache[3] = 3  # freq = 1
        
        # Access items 1 and 2
        _ = cache[1]  # freq = 2
        _ = cache[2]  # freq = 2
        
        # Now: 1 has freq 2, 2 has freq 2, 3 has freq 1
        # popitem() should remove item 3 (lowest frequency)
        key, _ = cache.popitem()
        self.assertEqual(key, 3, 
            "Item with lowest frequency (3) should be evicted first")




















if __name__ == '__main__':
    unittest.main()
