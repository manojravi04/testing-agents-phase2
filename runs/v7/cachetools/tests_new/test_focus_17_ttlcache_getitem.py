import pytest
from cachetools import TTLCache

class FakeTimer:
    """Fake timer for testing TTLCache without using real time."""

    def __init__(self, start_time=0):
        self.current_time = start_time

    def __call__(self):
        return self.current_time

def test_expired_key_raises_keyerror():
    """Test that accessing an expired key raises KeyError.
    
    The key exists but is expired, so timer() > expires,
    making expired = True, and __missing__ is called.
    """
    timer = FakeTimer()
    cache = TTLCache(maxsize=10, ttl=1, timer=timer)
    cache['key1'] = 'value1'
    timer.current_time = 10
    with pytest.raises(KeyError):
        cache['key1']

def test_valid_key_returns_value():
    """Test that accessing a valid key returns the cached value.
    
    The key exists and is not expired, so timer() <= expires,
    making expired = False, and the cached value is returned.
    """
    timer = FakeTimer()
    cache = TTLCache(maxsize=10, ttl=100, timer=timer)
    cache['key1'] = 'value1'
    assert cache['key1'] == 'value1'

def test_key_at_exactly_ttl_boundary():
    """Test behavior when time is exactly at TTL boundary.
    
    The condition is timer() <= expires, so exactly at TTL
    the key is still valid and returns the cached value.
    """
    timer = FakeTimer()
    cache = TTLCache(maxsize=10, ttl=1, timer=timer)
    cache['key1'] = 'value1'
    timer.current_time = 1
    assert cache['key1'] == 'value1'

def test_key_just_past_ttl():
    """Test behavior when time is just past TTL.
    
    The condition is timer() <= expires, so just past TTL
    the key is expired and raises KeyError.
    """
    timer = FakeTimer()
    cache = TTLCache(maxsize=10, ttl=1, timer=timer)
    cache['key1'] = 'value1'
    timer.current_time = 1.0001
    with pytest.raises(KeyError):
        cache['key1']

def test_multiple_keys_with_expiry():
    """Test multiple keys with different expiry times.
    
    Set multiple keys, then advance time to expire some of them.
    """
    timer = FakeTimer()
    cache = TTLCache(maxsize=10, ttl=1, timer=timer)
    cache['key1'] = 'value1'
    cache['key2'] = 'value2'
    cache['key3'] = 'value3'
    assert cache['key1'] == 'value1'
    assert cache['key2'] == 'value2'
    assert cache['key3'] == 'value3'
    timer.current_time = 10
    with pytest.raises(KeyError):
        cache['key1']
    with pytest.raises(KeyError):
        cache['key2']
    with pytest.raises(KeyError):
        cache['key3']

def test_cache_size_after_expiry():
    """Test that expired keys are removed from cache.
    
    After accessing expired keys, they should be removed.
    """
    timer = FakeTimer()
    cache = TTLCache(maxsize=2, ttl=1, timer=timer)
    cache['key1'] = 'value1'
    cache['key2'] = 'value2'
    assert len(cache) == 2
    timer.current_time = 10
    with pytest.raises(KeyError):
        cache['key1']
    with pytest.raises(KeyError):
        cache['key2']
    assert len(cache) == 0
