"""Tests for TTLCache boundary conditions."""
import time
from unittest.mock import patch
import cachetools
from cachetools import TTLCache


def test_ttl_cache_expiry_boundary():
    """Test TTLCache expiry at exact boundary."""
    cache = TTLCache(maxsize=2, ttl=1)
    cache['a'] = 1
    cache['b'] = 2
    
    # Immediately after setting, both should exist
    assert 'a' in cache
    assert 'b' in cache
    
    # Sleep for exactly 1 second
    time.sleep(1.0)
    
    # Now 'a' should be expired (time >= expires)
    # key1 expires at 200, so 200 >= 200, it should be expired
    # key2 expires at 300, so 200 < 300, it should not be expired
    assert 'a' not in cache
    assert 'b' in cache


def test_ttl_cache_expiry_just_after():
    """Test TTLCache expiry just after boundary."""
    cache = TTLCache(maxsize=2, ttl=0.5)
    cache['a'] = 1
    cache['b'] = 2
    
    time.sleep(0.51)  # Sleep just past the TTL
    
    # Both should be expired now
    assert 'a' not in cache
    assert 'b' not in cache


def test_ttl_cache_expiry_just_before():
    """Test TTLCache expiry just before boundary."""
    cache = TTLCache(maxsize=2, ttl=0.5)
    cache['a'] = 1
    cache['b'] = 2
    
    time.sleep(0.49)  # Sleep just before the TTL
    
    # Both should still be valid
    assert 'a' in cache
    assert 'b' in cache


def test_ttl_cache_get_expired():
    """Test TTLCache.get with expired items."""
    cache = TTLCache(maxsize=2, ttl=0.1)
    cache['a'] = 1
    cache['b'] = 2
    
    time.sleep(0.15)  # Wait for expiration
    
    # get() should return default for expired items
    assert cache.get('a', 'default') == 'default'
    assert cache.get('b', 'default') == 'default'
    assert 'a' not in cache
    assert 'b' not in cache


def test_ttl_cache_setdefault_expired():
    """Test TTLCache.setdefault with expired items."""
    cache = TTLCache(maxsize=2, ttl=0.1)
    cache['a'] = 1
    cache['b'] = 2
    
    time.sleep(0.15)  # Wait for expiration
    
    # setdefault on expired item should set new value
    result = cache.setdefault('a', 'new_value')
    assert result == 'new_value'
    assert 'a' in cache
    assert cache['a'] == 'new_value'
