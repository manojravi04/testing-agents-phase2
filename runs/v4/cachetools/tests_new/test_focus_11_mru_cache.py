import unittest
import warnings
from cachetools.func import mru_cache

class MRUCacheTestCase(unittest.TestCase):
    """Test cases for mru_cache decorator."""

    def test_maxsize_none_unbounded(self):
        """Test that maxsize=None creates an unbounded cache."""
        with warnings.catch_warnings(record=True):
            warnings.simplefilter('always')
            decorator = mru_cache(maxsize=None)

        @decorator
        def func(x):
            return x * 2
        func(1)
        func(2)
        func(1)
        self.assertEqual(func(1), 2)

    def test_maxsize_integer(self):
        """Test that integer maxsize is used correctly."""
        with warnings.catch_warnings(record=True):
            warnings.simplefilter('always')
            decorator = mru_cache(maxsize=5)

        @decorator
        def func(x):
            return x * 2
        func(1)
        func(2)
        func(3)
        func(4)
        func(5)
        self.assertEqual(func(1), 2)
        self.assertEqual(func(2), 4)

    def test_cache_respects_mru_order(self):
        """Test that LRU eviction works correctly."""
        with warnings.catch_warnings(record=True):
            warnings.simplefilter('always')
            decorator = mru_cache(maxsize=3)

        @decorator
        def func(x):
            return x * 2
        func(1)
        func(2)
        func(3)
        self.assertEqual(func(1), 2)
        self.assertEqual(func(2), 4)
        self.assertEqual(func(3), 6)
        func(2)
        func(4)
        self.assertEqual(func(2), 4)
        self.assertEqual(func(4), 8)
        self.assertEqual(func(1), 2)

    def test_maxsize_zero(self):
        """Test that maxsize=0 means no caching."""
        with warnings.catch_warnings(record=True):
            warnings.simplefilter('always')
            decorator = mru_cache(maxsize=0)

        @decorator
        def func(x):
            return x * 2
        self.assertEqual(func(1), 2)
        self.assertEqual(func(1), 2)

    def test_maxsize_one(self):
        """Test that maxsize=1 keeps only one item."""
        with warnings.catch_warnings(record=True):
            warnings.simplefilter('always')
            decorator = mru_cache(maxsize=1)

        @decorator
        def func(x):
            return x * 2
        func(1)
        self.assertEqual(func(1), 2)
        func(2)
        self.assertEqual(func(2), 4)
        self.assertEqual(func(1), 2)

    def test_cache_eviction_at_limit(self):
        """Test that eviction happens exactly at maxsize limit."""
        with warnings.catch_warnings(record=True):
            warnings.simplefilter('always')
            decorator = mru_cache(maxsize=2)

        @decorator
        def func(x):
            return x * 2
        func(1)
        func(2)
        self.assertEqual(func(1), 2)
        self.assertEqual(func(2), 4)
        func(3)
        self.assertEqual(func(3), 6)
        self.assertEqual(func(1), 2)
        self.assertEqual(func(2), 4)

    def test_cache_access_updates_mru(self):
        """Test that accessing cached items updates their MRU position."""
        with warnings.catch_warnings(record=True):
            warnings.simplefilter('always')
            decorator = mru_cache(maxsize=3)

        @decorator
        def func(x):
            return x * 2
        func(1)
        func(2)
        func(3)
        func(1)
        func(4)
        self.assertEqual(func(1), 2)
        self.assertEqual(func(4), 8)
        self.assertEqual(func(2), 4)
