import math
import pytest
from cachetools import TTLCache


class MockTimer:
    """Mock timer for testing TTLCache with predictable time values."""
    def __init__(self, start_time=0):
        self.current_time = start_time
    
    def __call__(self):
        return self.current_time


class TestTTLCacheContains:
    """Tests for TTLCache.__contains__ method focusing on expiration boundary."""
    
    def test_key_in_cache_before_expiration(self):
        """Key should be in cache when current time is before expiration."""
        timer = MockTimer()
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache['key'] = 'value'
        
        # Current time is 0, expiration is at 10
        # 0 < 10, so key should be in cache
        assert 'key' in cache
    
    def test_key_expired_at_expiration_time(self):
        """Key should NOT be in cache when current time equals expiration time."""
        timer = MockTimer()
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache['key'] = 'value'
        
        # Advance time to exactly the expiration time
        timer.current_time = 10
        
        # At exactly expiration time, key should NOT be in cache
        # This tests the < operator (not <=)
        assert 'key' not in cache
    
    def test_key_expired_after_expiration_time(self):
        """Key should NOT be in cache when current time is after expiration."""
        timer = MockTimer()
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache['key'] = 'value'
        
        # Advance time past the expiration time
        timer.current_time = 11
        
        # After expiration, key should NOT be in cache
        assert 'key' not in cache
    
    def test_key_not_in_cache_from_start(self):
        """Key should NOT be in cache if it was never added."""
        timer = MockTimer()
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        
        # Key was never added
        assert 'key' not in cache
    
    def test_key_in_cache_with_zero_ttl(self):
        """Key should NOT be in cache when TTL is 0."""
        timer = MockTimer()
        cache = TTLCache(maxsize=10, ttl=0, timer=timer)
        cache['key'] = 'value'
        
        # With TTL=0, item expires immediately
        # Current time 0, expiration is at 0
        # 0 < 0 is False, so key should NOT be in cache
        assert 'key' not in cache
    
    def test_key_in_cache_with_infinite_ttl(self):
        """Key should be in cache with infinite TTL."""
        timer = MockTimer()
        cache = TTLCache(maxsize=10, ttl=math.inf, timer=timer)
        cache['key'] = 'value'
        
        # With infinite TTL, key should always be in cache
        assert 'key' in cache
    
    def test_key_in_cache_with_small_ttl(self):
        """Key should be in cache with small TTL before expiration."""
        timer = MockTimer()
        cache = TTLCache(maxsize=10, ttl=1, timer=timer)
        cache['key'] = 'value'
        
        # Current time 0, expiration at 1
        # 0 < 1, so key should be in cache
        assert 'key' in cache
    
    def test_key_in_cache_with_negative_time(self):
        """Key should be in cache even with negative timer values."""
        timer = MockTimer(start_time=-100)
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache['key'] = 'value'
        
        # Current time is -100, expiration is at -90
        # -100 < -90, so key should be in cache
        assert 'key' in cache