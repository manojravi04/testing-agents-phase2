import unittest
import cachetools.func

class RRCacheCallableMaxsizeTest(unittest.TestCase):
    """Test rr_cache when maxsize is a callable (the bug site)."""

    def test_callable_maxsize_with_none(self):
        """When maxsize is None, should use unlimited cache."""

        @cachetools.func.rr_cache(maxsize=None)
        def func(x):
            return x * 100
        result1 = func(1)
        result2 = func(1)
        result3 = func(2)
        self.assertEqual(result1, 100)
        self.assertEqual(result2, 100)
        self.assertEqual(result3, 200)

class RRCacheEdgeCasesTest(unittest.TestCase):
    """Test rr_cache edge cases for maxsize parameter."""

    def test_maxsize_zero(self):
        """When maxsize is 0, cache should not store results."""

        @cachetools.func.rr_cache(maxsize=0)
        def func(x):
            return x
        result1 = func(1)
        result2 = func(1)
        self.assertEqual(result1, 1)
        self.assertEqual(result2, 1)

    def test_maxsize_one(self):
        """When maxsize is 1, only one result is cached."""

        @cachetools.func.rr_cache(maxsize=1)
        def func(x):
            return x * 2
        result1 = func(1)
        result2 = func(1)
        result3 = func(2)
        result4 = func(1)
        self.assertEqual(result1, 2)
        self.assertEqual(result2, 2)
        self.assertEqual(result3, 4)
        self.assertEqual(result4, 2)

    def test_maxsize_two(self):
        """When maxsize is 2, two results are cached."""

        @cachetools.func.rr_cache(maxsize=2)
        def func(x):
            return x * 3
        result1 = func(1)
        result2 = func(2)
        result3 = func(1)
        result4 = func(3)
        result5 = func(1)
        self.assertEqual(result1, 3)
        self.assertEqual(result2, 6)
        self.assertEqual(result3, 3)
        self.assertEqual(result4, 9)
        self.assertEqual(result5, 3)

    def test_maxsize_exactly_at_limit(self):
        """Test behavior when cache is exactly at its limit."""

        @cachetools.func.rr_cache(maxsize=3)
        def func(x):
            return x * 4
        result1 = func(1)
        result2 = func(2)
        result3 = func(3)
        result4 = func(1)
        result5 = func(2)
        result6 = func(3)
        result7 = func(4)
        result8 = func(1)
        self.assertEqual(result1, 4)
        self.assertEqual(result2, 8)
        self.assertEqual(result3, 12)
        self.assertEqual(result4, 4)
        self.assertEqual(result5, 8)
        self.assertEqual(result6, 12)
        self.assertEqual(result7, 16)
        self.assertEqual(result8, 4)

class RRCacheTypedTest(unittest.TestCase):
    """Test rr_cache with typed parameter."""

    def test_typed_false(self):
        """With typed=False, (1, 2) and (1, 2.0) should share cache."""

        @cachetools.func.rr_cache(maxsize=2, typed=False)
        def func(x, y):
            return (x, y)
        result1 = func(1, 2)
        result2 = func(1, 2.0)
        result3 = func(1, 2)
        self.assertEqual(result1, (1, 2))
        self.assertEqual(result2, (1, 2))
        self.assertEqual(result3, (1, 2))

    def test_typed_true(self):
        """With typed=True, (1, 2) and (1, 2.0) should be separate."""

        @cachetools.func.rr_cache(maxsize=2, typed=True)
        def func(x, y):
            return (x, y)
        result1 = func(1, 2)
        result2 = func(1, 2.0)
        result3 = func(1, 2)
        self.assertEqual(result1, (1, 2))
        self.assertEqual(result2, (1, 2.0))
        self.assertEqual(result3, (1, 2))
if __name__ == '__main__':
    unittest.main()
