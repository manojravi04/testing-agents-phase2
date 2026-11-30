import pytest
from cachetools import TTLCache

class FakeTimer:
    """Fake timer for testing TTLCache with controlled time progression."""

    def __init__(self, start=0):
        self._time = start

    def __call__(self):
        return self._time

    def advance(self, delta):
        self._time += delta

def test_contains_empty_cache():
    """Empty cache does not contain any keys."""
    timer = FakeTimer(start=0)
    cache = TTLCache(maxsize=10, ttl=5, timer=timer)
    assert len(cache) == 0
    assert 'any_key' not in cache

def test_contains_ttl_zero():
    """Item with ttl=0 expires immediately."""
    timer = FakeTimer(start=0)
    cache = TTLCache(maxsize=10, ttl=0, timer=timer)
    cache['key'] = 'value'
    assert 'key' not in cache

def test_contains_after_multiple_operations():
    """Item presence after insert, access, and time advance."""
    timer = FakeTimer(start=0)
    cache = TTLCache(maxsize=10, ttl=10, timer=timer)
    cache['key'] = 'value'
    assert 'key' in cache
    value = cache['key']
    assert value == 'value'
    assert 'key' in cache
    timer.advance(5)
    assert 'key' in cache
    timer.advance(5)
    assert 'key' not in cache

def test_contains_cache_full_with_expiry():
    """Behavior when cache is full and items expire."""
    timer = FakeTimer(start=0)
    cache = TTLCache(maxsize=2, ttl=5, timer=timer)
    cache['key1'] = 'value1'
    cache['key2'] = 'value2'
    assert 'key1' in cache
    assert 'key2' in cache
    timer.advance(6)
    assert 'key1' not in cache
    assert 'key2' not in cache
    cache['key3'] = 'value3'
    assert 'key3' in cache

def test_contains_very_long_ttl():
    """Item with very long TTL remains present."""
    timer = FakeTimer(start=0)
    cache = TTLCache(maxsize=10, ttl=1000000, timer=timer)
    cache['key'] = 'value'
    timer.advance(999999)
    assert 'key' in cache
    timer.advance(1)
    assert 'key' not in cache

def test_contains_with_infinity_ttl():
    """Item with infinite TTL never expires."""
    import math
    timer = FakeTimer(start=0)
    cache = TTLCache(maxsize=10, ttl=math.inf, timer=timer)
    cache['key'] = 'value'
    timer.advance(1000000)
    assert 'key' in cache

def test_contains_consistency_with_get():
    """Consistency between 'in' operator and get() method."""
    timer = FakeTimer(start=0)
    cache = TTLCache(maxsize=10, ttl=5, timer=timer)
    cache['key'] = 'value'
    assert 'key' in cache
    assert cache.get('key') == 'value'
    timer.advance(6)
    assert 'key' not in cache
    assert cache.get('key') is None
