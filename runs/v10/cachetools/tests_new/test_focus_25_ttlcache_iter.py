import math
import pytest
from cachetools import TTLCache

class Timer:
    """Fake timer for testing."""

    def __init__(self, start=0.0):
        self._time = start

    def __enter__(self):
        return self._time

    def __exit__(self, *args):
        pass

    def __call__(self):
        return self._time

def test_iter_empty_cache():
    """Iteration over empty TTLCache yields nothing."""
    cache = TTLCache(maxsize=3, ttl=1, timer=Timer())
    assert list(cache) == []

def test_iter_all_valid_items():
    """Iteration yields all keys when none have expired."""
    cache = TTLCache(maxsize=5, ttl=10, timer=Timer(0))
    cache[1] = 'one'
    cache[2] = 'two'
    cache[3] = 'three'
    result = list(cache)
    assert set(result) == {1, 2, 3}

def test_iter_default_timer():
    """Iteration works with default timer (time.monotonic)."""
    cache = TTLCache(maxsize=5, ttl=10)
    cache[1] = 'one'
    cache[2] = 'two'
    result = list(cache)
    assert set(result) == {1, 2}
