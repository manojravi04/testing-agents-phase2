import pytest
from cachetools import TTLCache

class FakeTimer:
    """Fake timer for testing TTLCache with predictable time values."""

    def __init__(self, start=0):
        self._time = start

    def __call__(self):
        return self._time

    def advance(self, delta):
        self._time += delta

def test_contains_key_not_added():
    """Key that was never added should return False."""
    cache = TTLCache(maxsize=10, ttl=100, timer=FakeTimer())
    assert cache.__contains__('nonexistent') is False

def test_contains_key_in_cache_before_expiry():
    """Key added should be found when timer is before expires time."""
    cache = TTLCache(maxsize=10, ttl=100, timer=FakeTimer())
    cache['key'] = 'value'
    assert cache.__contains__('key') is True

def test_contains_key_just_after_expiry():
    """Key just after expiry time should NOT be in cache."""
    cache = TTLCache(maxsize=10, ttl=100, timer=FakeTimer())
    cache['key'] = 'value'
    cache.timer.advance(101)
    assert cache.__contains__('key') is False

def test_contains_key_after_multiple_adds():
    """Key should be found after multiple operations before expiry."""
    cache = TTLCache(maxsize=10, ttl=50, timer=FakeTimer())
    cache['key1'] = 'value1'
    cache['key2'] = 'value2'
    cache['key3'] = 'value3'
    assert cache.__contains__('key1') is True
    assert cache.__contains__('key2') is True
    assert cache.__contains__('key3') is True

def test_contains_key_after_expiry_with_multiple_keys():
    """All keys should be expired after timer passes expiry."""
    cache = TTLCache(maxsize=10, ttl=50, timer=FakeTimer())
    cache['key1'] = 'value1'
    cache['key2'] = 'value2'
    cache['key3'] = 'value3'
    cache.timer.advance(51)
    assert cache.__contains__('key1') is False
    assert cache.__contains__('key2') is False
    assert cache.__contains__('key3') is False

def test_contains_empty_cache():
    """Empty cache should return False for any key."""
    cache = TTLCache(maxsize=10, ttl=100, timer=FakeTimer())
    assert cache.__contains__('anykey') is False

def test_contains_with_small_ttl():
    """Key with very small TTL should expire quickly."""
    cache = TTLCache(maxsize=10, ttl=1, timer=FakeTimer())
    cache['key'] = 'value'
    assert cache.__contains__('key') is True
    cache.timer.advance(1)
    assert cache.__contains__('key') is False
    cache.timer.advance(1)
    assert cache.__contains__('key') is False
