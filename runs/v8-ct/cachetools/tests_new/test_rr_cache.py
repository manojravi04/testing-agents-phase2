# line 106: reached by rr_cache(callable); documented result: maxsize=128
# line 106: reached by rr_cache(maxsize=128); documented result: maxsize=128

import unittest
from cachetools.func import rr_cache


class MockCallable:
    """A mock callable that is not the actual random.choice."""
    def __call__(self, *args, **kwargs):
        return None


class RRDecoratorTest(unittest.TestCase):
    """Tests for rr_cache decorator."""

    def test_default_maxsize(self):
        """Test that default maxsize is 128 (from docs)."""
        @rr_cache
        def f(x):
            return x
        self.assertEqual(f.cache.maxsize, 128)






    def test_cache_info_default(self):
        """Test cache_info shows correct size."""
        @rr_cache
        def f(x):
            return x
        info = f.cache_info()
        # currsize should start at 0
        self.assertEqual(info.currsize, 0)
        # maxsize should be 128
        self.assertEqual(info.maxsize, 128)

