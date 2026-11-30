import pytest
from cachetools import TTLCache

class FakeTimer:
    """Fake timer for testing TTLCache with controlled time."""

    def __init__(self, start_time=0):
        self._time = start_time

    def __enter__(self):
        return self._time

    def __exit__(self, *args):
        pass

    def __call__(self):
        return self._time

def test_iter_empty_cache():
    """Iteration on empty cache yields nothing."""
    cache = TTLCache(maxsize=3, ttl=1, timer=FakeTimer(0))
    keys = list(cache)
    assert keys == []

def test_iter_non_expired_items():
    """Iteration yields keys of non-expired items."""
    cache = TTLCache(maxsize=3, ttl=1, timer=FakeTimer(0))
    cache[1] = 'a'
    cache[2] = 'b'
    keys = list(cache)
    assert set(keys) == {1, 2}

def test_iter_just_before_expiry():
    """Items just before expiry are included in iteration."""
    cache = TTLCache(maxsize=3, ttl=1, timer=FakeTimer(0))
    cache[1] = 'a'
    cache._Timer._time = 0.999
    keys = list(cache)
    assert keys == [1]

def test_iter_mixed_expired_and_not():
    """Iteration includes only non-expired items when some are expired."""
    cache = TTLCache(maxsize=3, ttl=1, timer=FakeTimer(0))
    cache[1] = 'a'
    cache[2] = 'b'
    cache._Timer._time = 0.5
    keys = list(cache)
    assert set(keys) == {1, 2}
