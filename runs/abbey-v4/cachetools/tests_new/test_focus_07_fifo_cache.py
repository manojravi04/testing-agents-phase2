import unittest
import cachetools.func


class FIFOCacheTest(unittest.TestCase):

    def test_maxsize_none_unbounded(self):
        """Test that maxsize=None creates an unbounded cache."""
        @cachetools.func.fifo_cache(maxsize=None)
        def func(x):
            return x * 2

        self.assertEqual(func(1), 2)
        self.assertEqual(func(1), 2)  # Should be cached
        self.assertEqual(func(2), 4)

    def test_callable_maxsize(self):
        """Test that callable maxsize uses default FIFOCache(128)."""
        call_count = [0]

        def dynamic_maxsize(func):
            call_count[0] += 1
            return cachetools.func.fifo_cache(2)(func)

        @dynamic_maxsize
        def func(x):
            return x * 2

        self.assertEqual(func(1), 2)
        self.assertEqual(func(1), 2)  # Should be cached
        self.assertEqual(func(2), 4)
        # callable should be called once during decoration
        self.assertEqual(call_count[0], 1)

    def test_fifo_eviction_basic(self):
        """Test that FIFO eviction works correctly with maxsize=2."""
        # Step 1: func(1) - cache has [1]
        # Step 2: func(2) - cache has [1, 2]
        # Step 3: func(3) - evicts 1, cache has [2, 3]
        # Step 4: func(1) should return None (evicted)
        @cachetools.func.fifo_cache(maxsize=2)
        def func(x):
            return x * 2

        func(1)
        func(2)
        func(3)
        self.assertIsNone(func(1))  # 1 was evicted
        self.assertEqual(func(2), 4)  # 2 is still cached
        self.assertEqual(func(3), 6)  # 3 is still cached

    def test_fifo_order_preserved(self):
        """Test that FIFO maintains insertion order for eviction."""
        # Step 1-3: func(1), func(2), func(3) - cache has [1, 2, 3]
        # Step 4: func(4) - evicts 1 (first inserted), cache has [2, 3, 4]
        @cachetools.func.fifo_cache(maxsize=3)
        def func(x):
            return x * 2

        func(1)
        func(2)
        func(3)
        func(4)

        self.assertIsNone(func(1))  # 1 evicted (oldest)
        self.assertEqual(func(2), 4)  # 2 still cached
        self.assertEqual(func(3), 6)  # 3 still cached
        self.assertEqual(func(4), 8)  # 4 still cached

    def test_fifo_many_calls_eviction(self):
        """Test FIFO with many calls and multiple evictions."""
        # Call 5 items with maxsize=3, should evict first 2
        @cachetools.func.fifo_cache(maxsize=3)
        def func(x):
            return x * 2

        for i in range(5):
            func(i)

        # Items 0, 1 should be evicted (oldest)
        self.assertIsNone(func(0))
        self.assertIsNone(func(1))
        # Items 2, 3, 4 should remain (newest)
        self.assertEqual(func(2), 4)
        self.assertEqual(func(3), 6)
        self.assertEqual(func(4), 8)

    def test_fifo_cache_with_typed(self):
        """Test FIFO cache with typed parameter."""
        # Step 1: func(1) - cache has [1]
        # Step 2: func(2) - cache has [1, 2]
        # Step 3: func(3) - evicts 1, cache has [2, 3]
        @cachetools.func.fifo_cache(maxsize=2, typed=True)
        def func(x):
            return x * 2

        func(1)
        func(2)
        func(3)

        self.assertIsNone(func(1))  # 1 was evicted
        self.assertEqual(func(2), 4)  # 2 is still cached
        self.assertEqual(func(3), 6)  # 3 is still cached

    def test_fifo_cache_default_maxsize(self):
        """Test FIFO cache with default maxsize of 128."""
        @cachetools.func.fifo_cache()
        def func(x):
            return x * 2

        # Should work with default maxsize
        func(1)
        func(2)
        self.assertEqual(func(1), 2)
        self.assertEqual(func(2), 4)

    def test_fifo_cache_maxsize_zero(self):
        """Test FIFO cache with maxsize=0 (edge case)."""
        @cachetools.func.fifo_cache(maxsize=0)
        def func(x):
            return x * 2

        # With maxsize=0, no items should be cached
        func(1)
        self.assertIsNone(func(1))  # Should not be cached
        func(2)
        self.assertIsNone(func(2))  # Should not be cached