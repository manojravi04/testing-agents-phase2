import math
import pytest
from cachetools import TLRUCache

class Timer:
    """Fake timer for testing, similar to existing tests."""

    def __init__(self, initial=0):
        self._time = initial

    def __call__(self):
        return self._time

    def advance(self, delta):
        self._time += delta

def test_contains_key_never_added():
    """Key that was never added to cache should return False."""
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100, timer=Timer(0))
    assert 1 not in cache

def test_contains_key_exists_not_expired():
    """Key that exists and is not expired should return True."""
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100, timer=Timer(0))
    cache[1] = 'value'
    assert 1 in cache

def test_contains_key_expired_just_past():
    """Key that has expired (timer >= expires) should return False."""
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 10, timer=Timer(0))
    cache[1] = 'value'
    cache.timer.advance(11)
    assert 1 not in cache

def test_contains_key_at_exact_expiry_boundary():
    """Key at exact expiry time (timer == expires) - test boundary behavior."""
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 10, timer=Timer(0))
    cache[1] = 'value'
    cache.timer.advance(10)
    assert 1 not in cache

def test_contains_key_just_before_expiry():
    """Key just before expiry (timer < expires) should return True."""
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 10, timer=Timer(0))
    cache[1] = 'value'
    cache.timer.advance(9)
    assert 1 in cache

def test_contains_consistency_with_get():
    """Consistency check: __contains__ and get should agree on key presence."""
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100, timer=Timer(0))
    cache[1] = 'value1'
    cache[2] = 'value2'
    assert 1 in cache
    assert cache.get(1) == 'value1'
    assert 3 not in cache
    assert cache.get(3) is None

def test_contains_consistency_with_iteration():
    """Consistency check: __contains__ and iteration should agree on key presence."""
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100, timer=Timer(0))
    cache[1] = 'value1'
    cache[2] = 'value2'
    assert 1 in cache
    assert 2 in cache
    assert list(cache) == [1, 2]

def test_contains_key_missing_raises_keyerror():
    """Accessing missing key should raise KeyError."""
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100, timer=Timer(0))
    with pytest.raises(KeyError):
        cache[999]

def test_contains_empty_cache():
    """Empty cache should not contain any keys."""
    cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=Timer(0))
    assert 1 not in cache
    assert 2 not in cache
    assert list(cache) == []
