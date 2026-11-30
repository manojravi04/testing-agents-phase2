"""Tests for Cache.__setitem__ boundary conditions."""
import unittest
import cachetools


class CacheSetItemTest(unittest.TestCase):
    """Test Cache.__setitem__ with various boundary conditions."""

    def test_value_too_large_raises(self):
        """Test that ValueError is raised when value is too large."""
        cache = cachetools.Cache(maxsize=1, getsizeof=lambda x: x)
        # Value of size 2 is too large for maxsize=1
        with self.assertRaises(ValueError):
            cache[1] = 2

    def test_value_too_large_with_default_getsizeof(self):
        """Test that ValueError is raised with default getsizeof."""
        cache = cachetools.Cache(maxsize=1)
        # Default getsizeof returns 1, so size 2 should raise
        with self.assertRaises(ValueError):
            cache[1] = "ab"  # string of length 2, but default getsizeof returns 1

    def test_update_increases_size_correctly(self):
        """Test that updating a key increases currsize correctly."""
        cache = cachetools.Cache(maxsize=5, getsizeof=lambda x: x)
        cache[1] = 1  # size 1
        self.assertEqual(1, cache.currsize)
        cache[1] = 10  # size 2, increase by 1
        self.assertEqual(2, cache.currsize)
        self.assertEqual(10, cache[1])

    def test_update_same_size_no_change(self):
        """Test that updating a key with same size doesn't change currsize."""
        cache = cachetools.Cache(maxsize=5, getsizeof=lambda x: x)
        cache[1] = 1  # size 1
        self.assertEqual(1, cache.currsize)
        cache[1] = 2  # size 1, no change
        self.assertEqual(1, cache.currsize)
        self.assertEqual(2, cache[1])

    def test_update_decreases_size(self):
        """Test that updating a key to smaller value decreases currsize."""
        cache = cachetools.Cache(maxsize=5, getsizeof=lambda x: x)
        cache[1] = 10  # size 10
        self.assertEqual(10, cache.currsize)
        cache[1] = 1  # size 1, decrease by 9
        self.assertEqual(1, cache.currsize)
        self.assertEqual(1, cache[1])

    def test_popitem_removes_lru(self):
        """Test that popitem removes the least recently used item."""
        cache = cachetools.Cache(maxsize=2, getsizeof=lambda x: x)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3  # should evict 1
        self.assertEqual(3, cache[3])
        self.assertNotIn(1, cache)
        self.assertIn(2, cache)
        self.assertIn(3, cache)

    def test_popitem_removes_lru_with_updates(self):
        """Test that popitem removes the least recently used item after updates."""
        cache = cachetools.Cache(maxsize=2, getsizeof=lambda x: x)
        cache[1] = 1
        cache[2] = 2
        cache[1] = 10  # update 1, now it's most recently used
        cache[3] = 3  # should evict 2
        self.assertEqual(3, cache[3])
        self.assertNotIn(2, cache)
        self.assertIn(1, cache)
        self.assertIn(3, cache)

    def test_popitem_removes_lru_with_get(self):
        """Test that popitem removes the least recently used item after gets."""
        cache = cachetools.Cache(maxsize=2, getsizeof=lambda x: x)
        cache[1] = 1
        cache[2] = 2
        _ = cache[1]  # access 1, now it's most recently used
        cache[3] = 3  # should evict 2
        self.assertEqual(3, cache[3])
        self.assertNotIn(2, cache)
        self.assertIn(1, cache)
        self.assertIn(3, cache)

    def test_popitem_removes_lru_with_ttl(self):
        """Test that popitem removes the least recently used item in TTLCache."""
        import time
        cache = cachetools.TTLCache(maxsize=2, ttl=100)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3  # should evict 1
        self.assertEqual(3, cache[3])
        self.assertNotIn(1, cache)
        self.assertIn(2, cache)
        self.assertIn(3, cache)

    def test_popitem_removes_lru_with_tlru(self):
        """Test that popitem removes the least recently used item in TLRUCache."""
        cache = cachetools.TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 1000)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3  # should evict 1
        self.assertEqual(3, cache[3])
        self.assertNotIn(1, cache)
        self.assertIn(2, cache)
        self.assertIn(3, cache)

    def test_popitem_removes_lru_with_lfu(self):
        """Test that popitem removes the least frequently used item in LFUCache."""
        cache = cachetools.LFUCache(maxsize=2)
        cache[1] = 1
        cache[2] = 2
        cache[1] = 10  # access 1 again
        cache[3] = 3  # should evict 2 (least frequently used)
        self.assertEqual(3, cache[3])
        self.assertNotIn(2, cache)
        self.assertIn(1, cache)
        self.assertIn(3, cache)

    def test_popitem_removes_lru_with_fifo(self):
        """Test that popitem removes the first inserted item in FIFOCache."""
        cache = cachetools.FIFOCache(maxsize=2)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3  # should evict 1 (first inserted)
        self.assertEqual(3, cache[3])
        self.assertNotIn(1, cache)
        self.assertIn(2, cache)
        self.assertIn(3, cache)

    def test_popitem_removes_lru_with_mru(self):
        """Test that popitem removes the most recently used item in MRUCache."""
        cache = cachetools.MRUCache(maxsize=2)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3  # should evict 2 (most recently used)
        self.assertEqual(3, cache[3])
        self.assertNotIn(2, cache)
        self.assertIn(1, cache)
        self.assertIn(3, cache)

    def test_popitem_removes_lru_with_rr(self):
        """Test that popitem removes a random item in RRCache."""
        cache = cachetools.RRCache(maxsize=2)
        cache[1] = 1
        cache[2] = 2
        result = cache.popitem()
        self.assertIn(result[0], [1, 2])
        self.assertEqual(len(cache), 1)

    def test_popitem_removes_lru_with_cached(self):
        """Test that popitem removes the least recently used item in cached."""
        cache = cachetools.LRUCache(maxsize=2)
        @cachetools.cached(cache=cache)
        def foo(x):
            return x * 2

        foo(1)
        foo(2)
        foo(3)  # should evict 1
        self.assertIn(3, cache)
        self.assertNotIn(1, cache)
        self.assertIn(2, cache)
