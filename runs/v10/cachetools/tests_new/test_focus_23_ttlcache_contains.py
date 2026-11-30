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

def test_contains_valid_item_before_expiry():
    """Item is present in cache before TTL expires."""
    timer = FakeTimer(start=0)
    cache = TTLCache(maxsize=10, ttl=5, timer=timer)
    cache['key'] = 'value'
    assert 'key' in cache

def test_contains_expired_item_after_ttl():
    """Item is absent from cache after TTL has been exceeded."""
    timer = FakeTimer(start=0)
    cache = TTLCache(maxsize=10, ttl=5, timer=timer)
    cache['key'] = 'value'
    timer.advance(6)
    assert 'key' not in cache

def test_contains_exactly_at_expiry_boundary():
    """Item status at exact TTL expiry time tests the < boundary condition."""
    timer = FakeTimer(start=0)
    cache = TTLCache(maxsize=10, ttl=5, timer=timer)
    cache['key'] = 'value'
    timer.advance(5)
    assert 'key' not in cache

def test_contains_just_before_expiry():
    """Item is present just before TTL expires."""
    timer = FakeTimer(start=0)
    cache = TTLCache(maxsize=10, ttl=5, timer=timer)
    cache['key'] = 'value'
    timer.advance(4)
    assert 'key' in cache

def test_contains_missing_key_raises_keyerror():
    """Accessing missing key raises KeyError."""
    timer = FakeTimer(start=0)
    cache = TTLCache(maxsize=10, ttl=5, timer=timer)
    with pytest.raises(KeyError):
        cache['nonexistent_key']

def test_contains_multiple_items_different_expiry():
    """Multiple items with different insertion times."""
    timer = FakeTimer(start=0)
    cache = TTLCache(maxsize=10, ttl=5, timer=timer)
    cache['key1'] = 'value1'
    cache['key2'] = 'value2'
    cache['key3'] = 'value3'
    timer.advance(3)
    assert 'key1' in cache
    assert 'key2' in cache
    assert 'key3' in cache
    timer.advance(3)
    assert 'key1' not in cache
    assert 'key2' not in cache
    assert 'key3' not in cache

def test_contains_with_small_maxsize():
    """Contains works correctly with small cache size."""
    timer = FakeTimer(start=0)
    cache = TTLCache(maxsize=2, ttl=5, timer=timer)
    cache['key1'] = 'value1'
    cache['key2'] = 'value2'
    assert 'key1' in cache
    assert 'key2' in cache
    timer.advance(1)
    assert 'key1' in cache
    assert 'key2' in cache

def test_contains_just_past_expiry():
    """Item absent just past the exact expiry time."""
    timer = FakeTimer(start=0)
    cache = TTLCache(maxsize=10, ttl=5, timer=timer)
    cache['key'] = 'value'
    timer.advance(5)
    assert 'key' not in cache
    timer.advance(0.1)
    assert 'key' not in cache
