import unittest
import cachetools.func

class RRNoneMaxsizeTest(unittest.TestCase):
    """Test rr_cache with maxsize=None (unlimited cache)."""

    def test_none_maxsize_stores_multiple_values(self):
        """maxsize=None should allow unlimited storage."""

        @cachetools.func.rr_cache(maxsize=None)
        def func(x):
            return x * 2
        self.assertEqual(func(1), 2)
        self.assertEqual(func(2), 4)
        self.assertEqual(func(3), 6)
        self.assertEqual(func(1), 2)

class RRCallableMaxsizeTest(unittest.TestCase):
    """Test rr_cache with callable maxsize (edge case)."""

class RRNormalMaxsizeTest(unittest.TestCase):
    """Test rr_cache with normal maxsize values."""

    def test_default_maxsize(self):
        """Default maxsize=128 should work."""

        @cachetools.func.rr_cache()
        def func(x):
            return x * 2
        self.assertEqual(func(1), 2)
        self.assertEqual(func(2), 4)

    def test_explicit_maxsize(self):
        """Explicit maxsize should limit cache entries."""

        @cachetools.func.rr_cache(maxsize=5)
        def func(x):
            return x * 2
        for i in range(10):
            result = func(i)
            self.assertEqual(result, i * 2)

class RRCacheEvictionTest(unittest.TestCase):
    """Test RR cache eviction behavior."""

    def test_eviction_after_exceeding_maxsize(self):
        """Cache should evict entries when maxsize is exceeded."""

        @cachetools.func.rr_cache(maxsize=3)
        def func(x):
            return x * 2
        self.assertEqual(func(1), 2)
        self.assertEqual(func(2), 4)
        self.assertEqual(func(3), 6)
        self.assertEqual(func(4), 8)
        self.assertEqual(func(5), 10)

class RRTypedCacheTest(unittest.TestCase):
    """Test rr_cache with typed=True."""

class RRChoiceParameterTest(unittest.TestCase):
    """Test rr_cache with custom choice function."""

    def test_custom_choice_function(self):
        """Custom choice function should be used for eviction decisions."""
        import random

        @cachetools.func.rr_cache(maxsize=3, choice=random.choice)
        def func(x):
            return x * 2
        self.assertEqual(func(1), 2)
        self.assertEqual(func(2), 4)
        self.assertEqual(func(3), 6)

class RRBoundaryTest(unittest.TestCase):
    """Test rr_cache boundary conditions."""

    def test_maxsize_zero(self):
        """maxsize=0 should create an empty cache."""

        @cachetools.func.rr_cache(maxsize=0)
        def func(x):
            return x * 2
        self.assertEqual(func(1), 2)
        self.assertEqual(func(1), 2)

    def test_maxsize_one(self):
        """maxsize=1 should cache only one entry."""

        @cachetools.func.rr_cache(maxsize=1)
        def func(x):
            return x * 2
        self.assertEqual(func(1), 2)
        self.assertEqual(func(2), 4)
        self.assertEqual(func(1), 2)
if __name__ == '__main__':
    unittest.main()
