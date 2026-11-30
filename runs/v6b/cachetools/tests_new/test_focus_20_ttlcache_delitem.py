import pytest
from cachetools import TTLCache


class FakeTimer:
    """Fake timer for testing TTLCache with controlled time."""
    def __init__(self, start_time=0):
        self._time = start_time
    
    def __call__(self):
        return self._time
    
    def advance(self, seconds):
        self._time += seconds


def test_delitem_not_expired():
    """Deleting a non-expired item should succeed."""
    timer = FakeTimer(start_time=0)
    cache = TTLCache(maxsize=10, ttl=5, timer=timer)
    
    cache['key'] = 'value'
    
    # Item expires at time 5, current time is 0
    # 0 <= 5 is True, so deletion should work
    del cache['key']
    assert 'key' not in cache


def test_delitem_expired():
    """Deleting an expired item should raise KeyError."""
    timer = FakeTimer(start_time=0)
    cache = TTLCache(maxsize=10, ttl=5, timer=timer)
    
    cache['key'] = 'value'
    
    # Advance time past expiry (5 seconds)
    timer.advance(6)
    
    # 6 <= 5 is False, so condition not(...) is True, KeyError raised
    with pytest.raises(KeyError):
        del cache['key']


def test_delitem_at_expiry_boundary():
    """Deleting at exactly the expiry time should succeed."""
    timer = FakeTimer(start_time=0)
    cache = TTLCache(maxsize=10, ttl=5, timer=timer)
    
    cache['key'] = 'value'
    
    # Advance time to exactly expiry (5 seconds)
    timer.advance(5)
    
    # 5 <= 5 is True, so deletion should work
    del cache['key']
    assert 'key' not in cache


def test_delitem_just_after_expiry():
    """Deleting just after expiry should raise KeyError."""
    timer = FakeTimer(start_time=0)
    cache = TTLCache(maxsize=10, ttl=5, timer=timer)
    
    cache['key'] = 'value'
    
    # Advance time just past expiry (5.0001 seconds)
    timer.advance(5.0001)
    
    # 5.0001 <= 5 is False, so KeyError raised
    with pytest.raises(KeyError):
        del cache['key']


def test_delitem_multiple_items_partial_expiry():
    """Deleting one item should not affect others."""
    timer = FakeTimer(start_time=0)
    cache = TTLCache(maxsize=10, ttl=5, timer=timer)
    
    cache['key1'] = 'value1'
    cache['key2'] = 'value2'
    cache['key3'] = 'value3'
    
    # Advance time past expiry
    timer.advance(6)
    
    # All items should be expired
    with pytest.raises(KeyError):
        del cache['key1']
    
    with pytest.raises(KeyError):
        del cache['key2']
    
    with pytest.raises(KeyError):
        del cache['key3']


def test_delitem_small_ttl():
    """Deleting with very small TTL should work correctly."""
    timer = FakeTimer(start_time=0)
    cache = TTLCache(maxsize=10, ttl=1, timer=timer)
    
    cache['key'] = 'value'
    
    # 0 <= 1 is True, deletion should work
    del cache['key']
    assert 'key' not in cache
    
    # Advance past expiry
    timer.advance(2)
    
    # 2 <= 1 is False, should raise KeyError
    with pytest.raises(KeyError):
        del cache['key']


def test_delitem_large_ttl():
    """Deleting with large TTL should work correctly."""
    timer = FakeTimer(start_time=0)
    cache = TTLCache(maxsize=10, ttl=1000, timer=timer)
    
    cache['key'] = 'value'
    
    # Advance time but still within TTL
    timer.advance(100)
    
    # 100 <= 1000 is True, deletion should work
    del cache['key']
    assert 'key' not in cache


def test_delitem_nonexistent_key():
    """Deleting a non-existent key should raise KeyError."""
    timer = FakeTimer(start_time=0)
    cache = TTLCache(maxsize=10, ttl=5, timer=timer)
    
    # key doesn't exist, should raise KeyError
    with pytest.raises(KeyError):
        del cache['nonexistent']