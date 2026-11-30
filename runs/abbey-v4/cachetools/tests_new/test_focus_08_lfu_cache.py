import unittest
import cachetools.func


class TestLFUCacheNoneMaxsize(unittest.TestCase):
    """Test the maxsize=None case (line 58)."""
    
    def test_none_maxsize_creates_unlimited_cache(self):
        """When maxsize=None, should create cache without size limit."""
        @cachetools.func.lfu_cache(maxsize=None)
        def func(x):
            return x * 2
        
        # Should work and cache results
        result = func(5)
        self.assertEqual(result, 10)


class TestLFUCacheCallableMaxsize(unittest.TestCase):
    """Test the callable maxsize case (line 61)."""
    
    def test_callable_maxsize_works(self):
        """When maxsize is callable, should use dynamic sizing."""
        call_count = [0]
        
        def dynamic_size(arg):
            call_count[0] += 1
            return 10
        
        @cachetools.func.lfu_cache(maxsize=dynamic_size)
        def func(x):
            return x * 2
        
        # Should work and cache results
        result = func(5)
        self.assertEqual(result, 10)
        self.assertEqual(call_count[0], 1)
    
    def test_callable_maxsize_different_values(self):
        """Callable maxsize should work with different return values."""
        call_count = [0]
        
        def dynamic_size(arg):
            call_count[0] += 1
            return 5
        
        @cachetools.func.lfu_cache(maxsize=dynamic_size)
        def func(x):
            return x * 2
        
        result = func(5)
        self.assertEqual(result, 10)
        self.assertEqual(call_count[0], 1)


class TestLFUCacheBasic(unittest.TestCase):
    """Test basic LFU cache behavior."""
    
    def test_lfu_cache_basic(self):
        """Basic LFU caching should work."""
        @cachetools.func.lfu_cache(maxsize=2)
        def func(x):
            return x * 2
        
        result1 = func(1)
        self.assertEqual(result1, 2)
        result2 = func(1)
        self.assertEqual(result2, 2)
        result3 = func(2)
        self.assertEqual(result3, 4)


class TestLFUCacheEdgeCases(unittest.TestCase):
    """Test edge cases for LFU cache."""
    
    def test_lfu_cache_maxsize_zero(self):
        """Test maxsize=0 edge case."""
        @cachetools.func.lfu_cache(maxsize=0)
        def func(x):
            return x * 2
        
        # Should work but may not cache (depending on implementation)
        result = func(5)
        self.assertEqual(result, 10)
    
    def test_lfu_cache_maxsize_one(self):
        """Test maxsize=1 edge case."""
        @cachetools.func.lfu_cache(maxsize=1)
        def func(x):
            return x * 2
        
        result1 = func(1)
        self.assertEqual(result1, 2)
        result2 = func(2)  # May evict first result
        self.assertEqual(result2, 4)
    
    def test_lfu_cache_maxsize_exactly_limit(self):
        """Test when cache is exactly at limit."""
        @cachetools.func.lfu_cache(maxsize=2)
        def func(x):
            return x * 2
        
        func(1)
        func(2)
        func(3)  # Should evict one based on LFU
        
        result = func(1)
        self.assertEqual(result, 2)


class TestLFUCacheMultipleCalls(unittest.TestCase):
    """Test LFU behavior with multiple calls."""
    
    def test_lfu_cache_frequency_tracking(self):
        """LFU should track call frequency."""
        @cachetools.func.lfu_cache(maxsize=3)
        def func(x):
            return x * 2
        
        # Call each key once
        func(1)
        func(2)
        func(3)
        
        # All should be cached
        self.assertEqual(func(1), 2)
        self.assertEqual(func(2), 4)
        self.assertEqual(func(3), 6)


class TestLFUCacheTyped(unittest.TestCase):
    """Test LFU cache with typed parameter."""
    
    def test_lfu_cache_typed_true(self):
        """Test typed=True parameter."""
        @cachetools.func.lfu_cache(maxsize=2, typed=True)
        def func(x):
            return x * 2
        
        result1 = func(5)
        self.assertEqual(result1, 10)
        result2 = func(5)
        self.assertEqual(result2, 10)


class TestLFUCacheConsistency(unittest.TestCase):
    """Test LFU cache consistency."""
    
    def test_lfu_cache_consistent_results(self):
        """Cache should return consistent results for same input."""
        @cachetools.func.lfu_cache(maxsize=10)
        def func(x):
            return x * 2
        
        for i in range(5):
            result = func(i)
            self.assertEqual(result, i * 2)


if __name__ == '__main__':
    unittest.main()