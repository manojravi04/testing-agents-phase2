# Bug plan:
# line 61: return _cache(LFUCache(127), 128, typed)(maxsize)
# - When lfu_cache is used with a callable (decorator with parentheses), 
#   it creates LFUCache(127) but passes 128 as the second argument to _cache
# - Documented default maxsize is 128, so this should be LFUCache(128), 128
# - Test by checking cache size when callable is used as decorator

import unittest
from cachetools.func import lfu_cache


class LFUCacheDecoratorTest(unittest.TestCase):
    """Tests for lfu_cache decorator"""

    def test_default_maxsize(self):
        """Test default maxsize is 128 per documentation"""
        @lfu_cache
        def f(x):
            return x
        # Check cache info shows maxsize of 128
        info = f.cache_info()
        self.assertEqual(info.maxsize, 128)

















if __name__ == '__main__':
    unittest.main()
