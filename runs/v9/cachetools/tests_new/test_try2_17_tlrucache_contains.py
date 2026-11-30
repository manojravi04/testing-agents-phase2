import unittest
from cachetools import TLRUCache


class Timer:
    """Fake timer for testing."""
    def __init__(self, start=0):
        self._time = start
    
    def __call__(self):
        return self._time
    
    def advance(self, delta):
        self._time += delta


class TLRUCacheContainsEdgeTests(unittest.TestCase):
    """Test edge cases for TLRUCache.__contains__ method."""
    
    def test_contains_exactly_at_expiry_boundary(self):
        """Test that item is NOT in cache when timer equals expires exactly.
        
        With ttu returning t+100, item expires at time 100.
        When timer is exactly 100, 100 < 100 is False, so item not found.
        """
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=Timer())
        cache[1] = 1
        cache.timer.advance(100)  # timer = 100, expires = 100
        self.assertFalse(1 in cache)
    
    def test_contains_just_before_expiry(self):
        """Test that item IS in cache when timer is just before expires.
        
        With ttu returning t+100, item expires at time 100.
        When timer is 99.9 (or 99), 99 < 100 is True, so item found.
        """
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=Timer())
        cache[1] = 1
        cache.timer.advance(99)  # timer = 99, expires = 100
        self.assertTrue(1 in cache)
    
    def test_contains_with_negative_ttu(self):
        """Test item immediately expired when ttu returns negative value.
        
        ttu returns t-5, so expires = time - 5 = -5.
        At time 0, 0 < -5 is False, so item not found.
        """
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t - 5, timer=Timer())
        cache[1] = 1
        self.assertFalse(1 in cache)
    
    def test_contains_with_large_ttu(self):
        """Test item valid for extended period with large ttu.
        
        ttu returns t+10000, so expires at time 10000.
        At time 5000, 5000 < 10000 is True, so item found.
        """
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 10000, timer=Timer())
        cache[1] = 1
        cache.timer.advance(5000)
        self.assertTrue(1 in cache)
    
    def test_contains_after_many_contains_checks(self):
        """Test that multiple __contains__ checks don't affect validity.
        
        Each check should return True without modifying cache state.
        """
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=Timer())
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        
        # Check multiple times
        self.assertTrue(1 in cache)
        self.assertTrue(1 in cache)
        self.assertTrue(1 in cache)
        self.assertTrue(2 in cache)
        self.assertTrue(3 in cache)
        
        # All should still be valid
        self.assertTrue(1 in cache)
        self.assertTrue(2 in cache)
        self.assertTrue(3 in cache)
    
    def test_contains_with_maxsize_constraint(self):
        """Test contains works correctly when cache is at maxsize.
        
        With maxsize=2, add 3 items, oldest should be evicted.
        Check if evicted item is no longer in cache.
        """
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=Timer())
        cache[1] = 1  # Cache: [1]
        cache[2] = 2  # Cache: [1, 2]
        cache[3] = 3  # Cache: [2, 3], 1 evicted
        
        self.assertFalse(1 in cache)  # Should be evicted
        self.assertTrue(2 in cache)   # Should still be there
        self.assertTrue(3 in cache)   # Should still be there
    
    def test_contains_with_zero_time_ttu(self):
        """Test item validity when ttu returns current time (expires immediately).
        
        ttu returns t, so expires = time + 0 = time.
        At time 0, 0 < 0 is False, so item not found.
        """
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t, timer=Timer())
        cache[1] = 1
        # expires = 0, timer = 0, 0 < 0 is False
        self.assertFalse(1 in cache)
    
    def test_contains_with_incremental_time_advance(self):
        """Test item validity through incremental time advancement.
        
        Advance time in small increments to verify boundary behavior.
        """
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 10, timer=Timer())
        cache[1] = 1  # expires at time 10
        
        # At time 0, should be valid
        self.assertTrue(1 in cache)
        
        # Advance to time 5, still valid
        cache.timer.advance(5)
        self.assertTrue(1 in cache)
        
        # Advance to time 9, still valid
        cache.timer.advance(4)
        self.assertTrue(1 in cache)
        
        # Advance to time 10, should be expired
        cache.timer.advance(1)
        self.assertFalse(1 in cache)
    
    def test_contains_with_large_cache_size(self):
        """Test contains with a larger cache and multiple items.
        
        Verify all items are found when cache is large enough.
        """
        cache = TLRUCache(maxsize=100, ttu=lambda k, v, t: t + 1000, timer=Timer())
        for i in range(50):
            cache[i] = i
        
        # All items should be in cache
        for i in range(50):
            self.assertTrue(i in cache)
    
    def test_contains_with_missing_key_after_addition(self):
        """Test that missing keys return False even after adding other items.
        
        Adding item 2 should not affect lookup of item 1.
        """
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=Timer())
        cache[1] = 1
        
        # Item 1 should be found
        self.assertTrue(1 in cache)
        
        # Item 2 should not be found
        self.assertFalse(2 in cache)
        
        # Add item 2
        cache[2] = 2
        
        # Item 1 should still be found
        self.assertTrue(1 in cache)
        
        # Item 2 should now be found
        self.assertTrue(2 in cache)