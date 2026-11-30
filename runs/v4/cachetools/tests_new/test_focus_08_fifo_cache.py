import unittest
import cachetools.func

class FIFOEdgeCasesTest(unittest.TestCase):
    """Test edge cases and boundary conditions for fifo_cache decorator."""

    def test_fifo_cache_none_maxsize(self):
        """Test that maxsize=None returns unbounded cache."""

        @cachetools.func.fifo_cache(maxsize=None)
        def func(x):
            return x * 4
        func(1)
        func(2)
        func(3)
        func(4)
        self.assertEqual(func(1), 4)
        self.assertEqual(func(2), 8)
        self.assertEqual(func(3), 12)
        self.assertEqual(func(4), 16)

    def test_fifo_cache_one_item(self):
        """Test behavior with cache size of 1."""

        @cachetools.func.fifo_cache(maxsize=1)
        def func(x):
            return x * 10
        func(1)
        self.assertEqual(func(1), 10)
        func(2)
        self.assertEqual(func(1), 10)
        self.assertEqual(func(2), 20)

    def test_fifo_cache_exact_limit(self):
        """Test behavior at exact cache limit."""

        @cachetools.func.fifo_cache(maxsize=3)
        def func(x):
            return x * 5
        func(1)
        func(2)
        func(3)
        self.assertEqual(func(1), 5)
        self.assertEqual(func(2), 10)
        self.assertEqual(func(3), 15)
        func(4)
        self.assertEqual(func(1), 20)
        self.assertEqual(func(2), 10)
        self.assertEqual(func(3), 15)
        self.assertEqual(func(4), 20)

    def test_fifo_cache_fifo_order(self):
        """Test that FIFO order is maintained correctly."""

        @cachetools.func.fifo_cache(maxsize=3)
        def func(x):
            return x * 11
        func(1)
        func(2)
        func(3)
        func(4)
        func(2)
        func(3)
        func(4)
        func(5)
        func(6)
        func(7)
        self.assertEqual(func(1), 11)
        self.assertEqual(func(2), 22)
        self.assertEqual(func(3), 33)
        self.assertEqual(func(4), 44)
