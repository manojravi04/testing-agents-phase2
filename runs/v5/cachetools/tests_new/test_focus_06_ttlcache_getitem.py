import unittest
from cachetools import TTLCache


class FakeTimer:
    """Fake timer for testing TTLCache with controlled time."""
    def __init__(self, start=0):
        self._time = start
    
    def __call__(self):
        return self._time
    
    def advance(self, seconds):
        self._time += seconds


class TestTTLCacheGetItem(unittest.TestCase):
    
    def test_getitem_non_expired(self):
        """Test getting a value that has not expired yet."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        
        cache['key'] = 'value'
        
        # Timer at 0, expires at 5, so not expired
        self.assertEqual(cache['key'], 'value')
    
    def test_getitem_expired(self):
        """Test getting a value that has expired - should raise KeyError."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=3, timer=timer)
        
        cache['key'] = 'value'
        
        # Advance time past TTL
        timer.advance(4)
        
        # Should raise KeyError for expired entry
        with self.assertRaises(KeyError):
            cache['key']
    
    def test_getitem_not_found(self):
        """Test getting a key that was never set - should raise KeyError."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        
        # Key never added
        with self.assertRaises(KeyError):
            cache['missing_key']
    
    def test_getitem_exactly_at_expiry(self):
        """Test getting a value exactly at expiry time."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=3, timer=timer)
        
        cache['key'] = 'value'
        
        # Advance time to exactly expiry
        timer.advance(3)
        
        # At exactly expiry, should still be valid (timer() <= expires)
        self.assertEqual(cache['key'], 'value')
    
    def test_getitem_just_past_expiry(self):
        """Test getting a value just past expiry time."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=3, timer=timer)
        
        cache['key'] = 'value'
        
        # Advance time just past expiry
        timer.advance(3.1)
        
        # Just past expiry, should raise KeyError
        with self.assertRaises(KeyError):
            cache['key']
    
    def test_getitem_multiple_expirations(self):
        """Test multiple items with different expiration times."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=5, ttl=2, timer=timer)
        
        cache['a'] = 'a_value'
        cache['b'] = 'b_value'
        
        # Both valid at time 0
        self.assertEqual(cache['a'], 'a_value')
        self.assertEqual(cache['b'], 'b_value')
        
        # Advance to time 1, both still valid
        timer.advance(1)
        self.assertEqual(cache['a'], 'a_value')
        self.assertEqual(cache['b'], 'b_value')
        
        # Advance to time 2, both expired
        timer.advance(1)
        with self.assertRaises(KeyError):
            cache['a']
        with self.assertRaises(KeyError):
            cache['b']
    
    def test_getitem_with_zero_ttl(self):
        """Test cache with zero TTL - all items immediately expire."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=0, timer=timer)
        
        cache['key'] = 'value'
        
        # Any access after setting should raise KeyError (expired immediately)
        with self.assertRaises(KeyError):
            cache['key']
    
    def test_getitem_refresh_on_access(self):
        """Test that accessing a valid item keeps it valid."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=2, timer=timer)
        
        cache['key'] = 'value'
        
        # First access at time 0
        self.assertEqual(cache['key'], 'value')
        
        # Advance past expiry
        timer.advance(3)
        
        # Should be expired now
        with self.assertRaises(KeyError):
            cache['key']
        
        # Set a new value
        cache['key'] = 'new_value'
        
        # Should be valid again
        self.assertEqual(cache['key'], 'new_value')
    
    def test_getitem_with_long_ttl(self):
        """Test cache with very long TTL."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=1000, timer=timer)
        
        cache['key'] = 'value'
        
        # Advance time significantly but not past TTL
        timer.advance(500)
        
        # Should still be valid
        self.assertEqual(cache['key'], 'value')
        
        # Advance past TTL
        timer.advance(501)
        
        # Should now be expired
        with self.assertRaises(KeyError):
            cache['key']