# Plan for rr_cache bug tests:
# line 106: callable(maxsize) branch uses RRCache(129, choice) but _cache(128, ...) - inconsistency
# documented maxsize default is 128, so cache size should be 128, not 129
# Tests below check that cache_info().maxsize equals the documented default of 128

import unittest
import cachetools.func as func


class RRDecoratorTest(unittest.TestCase):
    DECORATOR = staticmethod(func.rr_cache)

    def test_default_maxsize_in_cache_info(self):
        """When rr_cache is used without arguments, maxsize should be 128 per docs."""
        @self.DECORATOR
        def f(x):
            return x
        self.assertEqual(f.cache_info().maxsize, 128)





















if __name__ == '__main__':
    unittest.main()
