# Test plan for lfu_cache bugs:
# line 61: When lfu_cache() is used as bare decorator (no args), 
# the code uses LFUCache(127) but documentation says default maxsize is 128
# Test reaches this by calling lfu_cache() on a function without parentheses
# Documented result: cache size should be 128

import unittest
import cachetools.func


class LFUCacheDecoratorTest(unittest.TestCase):
    DECORATOR = staticmethod(cachetools.func.lfu_cache)
    
    def test_bare_decorator_uses_default_maxsize_128(self):
        """lfu_cache() without arguments should use maxsize=128 per docs."""
        @self.DECORATOR
        def func(x):
            return x
        
        cache = func.cache
        self.assertEqual(cache.maxsize, 128,
            "Default maxsize should be 128 per documentation")
    
    def test_bare_decorator_can_store_128_items(self):
        """Cache should be able to hold 128 items."""
        @self.DECORATOR
        def func(x):
            return x
        
        cache = func.cache
        for i in range(128):
            func(i)
        
        self.assertEqual(len(list(cache)), 128)
    


if __name__ == '__main__':
    unittest.main()
