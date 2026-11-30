import unittest
import warnings
from cachetools.func import mru_cache

class MRUCacheNoneMaxsizeTest(unittest.TestCase):
    """Test mru_cache with maxsize=None (unbounded cache)."""

    def test_none_maxsize_returns_callable(self):
        """maxsize=None should return a callable decorator."""
        d = mru_cache(maxsize=None)
        self.assertTrue(callable(d))

    def test_none_maxsize_with_deprecation(self):
        """maxsize=None should still raise deprecation warning."""
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter('always')
            d = mru_cache(maxsize=None)
            self.assertEqual(len(w), 1)
            self.assertIs(w[0].category, DeprecationWarning)

class MRUCacheCallableMaxsizeTest(unittest.TestCase):
    """Test mru_cache with callable maxsize."""

    def test_callable_maxsize_returns_callable(self):
        """When maxsize is callable, should return a callable decorator."""

        def my_func(x):
            return x * 2
        d = mru_cache(maxsize=my_func)
        self.assertTrue(callable(d))

    def test_callable_maxsize_applies_decorator(self):
        """Callable maxsize should wrap the function and apply MRU caching."""

        def my_func(x):
            my_func.called += 1
            return x * 2
        my_func.called = 0
        d = mru_cache(maxsize=my_func)
        wrapped = d(my_func)
        self.assertTrue(callable(wrapped))
        result1 = wrapped(5)
        self.assertEqual(result1, 10)
        self.assertEqual(my_func.called, 1)
        result2 = wrapped(5)
        self.assertEqual(result2, 10)
        self.assertEqual(my_func.called, 1)

class MRUCacheDefaultMaxsizeTest(unittest.TestCase):
    """Test mru_cache with default maxsize (128)."""

    def test_default_maxsize_returns_callable(self):
        """Default maxsize=128 should return a callable decorator."""
        d = mru_cache()
        self.assertTrue(callable(d))

class MRUCacheEvictionTest(unittest.TestCase):
    """Test MRU eviction behavior with various maxsize values."""

    def test_mru_evicts_oldest_when_full(self):
        """Cache should evict least recently used item when full."""

        def counter(x):
            counter.called += 1
            return x
        counter.called = 0
        d = mru_cache(maxsize=2)
        result1 = d(counter)
        self.assertEqual(result1, counter(1))
        self.assertEqual(counter.called, 1)
        result2 = d(counter)
        self.assertEqual(result2, counter(2))
        self.assertEqual(counter.called, 2)
        result3 = d(counter)
        self.assertEqual(result3, counter(3))
        self.assertEqual(counter.called, 3)

    def test_mru_cache_with_maxsize_1(self):
        """Cache with maxsize=1 should evict after each call."""

        def counter(x):
            counter.called += 1
            return x
        counter.called = 0
        d = mru_cache(maxsize=1)
        result1 = d(counter)
        self.assertEqual(result1, counter(1))
        self.assertEqual(counter.called, 1)
        result2 = d(counter)
        self.assertEqual(result2, counter(2))
        self.assertEqual(counter.called, 2)

    def test_mru_cache_with_maxsize_0(self):
        """Cache with maxsize=0 should behave as unbounded."""

        def counter(x):
            counter.called += 1
            return x
        counter.called = 0
        d = mru_cache(maxsize=0)
        for i in range(1, 6):
            result = d(counter)
            self.assertEqual(result, counter(i))
            self.assertEqual(counter.called, 1)

class MRUCacheTypedTest(unittest.TestCase):
    """Test mru_cache with typed parameter."""

    def test_typed_false_default(self):
        """typed=False is the default behavior."""
        d = mru_cache(maxsize=2, typed=False)
        self.assertTrue(callable(d))

    def test_typed_true_with_deprecation(self):
        """typed=True should still raise deprecation warning."""
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter('always')
            d = mru_cache(maxsize=2, typed=True)
            self.assertEqual(len(w), 1)
            self.assertIs(w[0].category, DeprecationWarning)

class MRUCacheMRUEvictionOrderTest(unittest.TestCase):
    """Test MRU eviction order - most recently used stays, least recently used goes."""

    def test_mru_keeps_most_recent(self):
        """Most recently accessed items should be kept in cache."""

        def counter(x):
            counter.called += 1
            return x
        counter.called = 0
        d = mru_cache(maxsize=2)
        d(counter)
        d(counter)
        d(counter)
        self.assertEqual(counter.called, 3)

class MRUCacheMultipleArgumentsTest(unittest.TestCase):
    """Test mru_cache with functions that have multiple arguments."""

    def test_mru_cache_with_multiple_args(self):
        """Cache should work with functions taking multiple arguments."""

        def add(x, y):
            add.called += 1
            return x + y
        add.called = 0
        d = mru_cache(maxsize=2)
        result1 = d(add, 1, 2)
        self.assertEqual(result1, 3)
        self.assertEqual(add.called, 1)
        result2 = d(add, 1, 2)
        self.assertEqual(result2, 3)
        self.assertEqual(add.called, 1)
        result3 = d(add, 3, 4)
        self.assertEqual(result3, 7)
        self.assertEqual(add.called, 2)
