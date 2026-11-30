"""Tests for TLRUCache.__delitem__ boundary conditions."""
import unittest
from cachetools import TLRUCache
import math


class FakeTimer:
    """Fake timer for testing."""
    def __init__(self, start_time=0):
        self.current_time = start_time
        self._lock = False
    
    def __enter__(self):
        return self.current_time
    
    def __exit__(self, *args):
        pass
    
    def __call__(self):
        return self.current_time


class TestTLRUCacheDelitem(unittest.TestCase):
    """Test __delitem__ boundary conditions for TLRUCache."""

    def test_delete_at_expiration_time_valid(self):
        """Item is valid when current time equals expiration time (<= boundary)."""
        cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: t + 10, timer=FakeTimer())
        cache[1] = 1
        self.assertEqual(0, cache.timer())
        
        # Item expires at time 10 (current 0 + ttu 10)
        # Test deletion at exactly expiration time (time == 10)
        # Should succeed because time <= expires (10 <= 10) is True
        cache.timer.current_time = 10
        del cache[1]
        self.assertFalse(1 in cache)
    
    def test_delete_just_after_expiration_raises_keyerror(self):
        """Item raises KeyError when current time is just past expiration time."""
        cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: t + 10, timer=FakeTimer())
        cache[1] = 1
        self.assertEqual(0, cache.timer())
        
        # Item expires at time 10
        # Test deletion at time 11 (just past expiration)
        # Should raise KeyError because time <= expires (11 <= 10) is False
        cache.timer.current_time = 11
        with self.assertRaises(KeyError):
            del cache[1]
    
    def test_delete_before_expiration_valid(self):
        """Item is valid when current time is before expiration time."""
        cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: t + 10, timer=FakeTimer())
        cache[1] = 1
        self.assertEqual(0, cache.timer())
        
        # Item expires at time 10
        # Test deletion at time 5 (before expiration)
        # Should succeed because time <= expires (5 <= 10) is True
        cache.timer.current_time = 5
        del cache[1]
        self.assertFalse(1 in cache)
    
    def test_delete_at_expiration_time_with_zero_ttl(self):
        """Item expires immediately when TTL is zero."""
        cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: 0, timer=FakeTimer())
        cache[1] = 1
        self.assertEqual(0, cache.timer())
        
        # Item expires at time 0 (current 0 + ttu 0)
        # Test deletion at exactly expiration time (time == 0)
        # Should succeed because time <= expires (0 <= 0) is True
        cache.timer.current_time = 0
        del cache[1]
        self.assertFalse(1 in cache)
    
    def test_delete_at_expiration_time_with_one_unit_ttl(self):
        """Item valid at expiration boundary with TTL of 1."""
        cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: 1, timer=FakeTimer())
        cache[1] = 1
        self.assertEqual(0, cache.timer())
        
        # Item expires at time 1 (current 0 + ttu 1)
        # Test deletion at exactly expiration time (time == 1)
        # Should succeed because time <= expires (1 <= 1) is True
        cache.timer.current_time = 1
        del cache[1]
        self.assertFalse(1 in cache)
    
    def test_delete_at_expiration_time_with_inf_ttl(self):
        """Item never expires with infinite TTL."""
        cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: math.inf, timer=FakeTimer())
        cache[1] = 1
        self.assertEqual(0, cache.timer())
        
        # Item expires at infinity
        # Test deletion at any finite time
        # Should succeed because time <= infinity is True
        cache.timer.current_time = 1000000
        del cache[1]
        self.assertFalse(1 in cache)
    
    def test_delete_multiple_items_at_expiration_boundary(self):
        """Multiple items can be deleted at their respective expiration boundaries."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 5, timer=FakeTimer())
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        self.assertEqual(0, cache.timer())
        
        # Items expire at time 5, 10, 15
        # Test deletion at exactly each expiration time
        cache.timer.current_time = 5
        del cache[1]
        self.assertFalse(1 in cache)
        
        cache.timer.current_time = 10
        del cache[2]
        self.assertFalse(2 in cache)
        
        cache.timer.current_time = 15
        del cache[3]
        self.assertFalse(3 in cache)


if __name__ == '__main__':
    unittest.main()