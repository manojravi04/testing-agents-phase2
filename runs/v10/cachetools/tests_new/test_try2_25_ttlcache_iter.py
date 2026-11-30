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

def test_iter_with_large_maxsize():
    """Iteration with large maxsize and many items."""
    cache = TTLCache(maxsize=100, ttl=10, timer=Timer(0))
    for i in range(50):
        cache[i] = f'value{i}'
    result = list(cache)
    assert len(result) == 50
    assert set(result) == set(range(50))

def test_iter_after_delete():
    """Iteration after deleting an item."""
    cache = TTLCache(maxsize=5, ttl=10, timer=Timer(0))
    cache[1] = 'one'
    cache[2] = 'two'
    cache[3] = 'three'
    del cache[2]
    result = list(cache)
    assert set(result) == {1, 3}
    assert 2 not in result

def test_iter_with_zero_ttl():
    """Iteration with zero TTL (items expire immediately)."""
    cache = TTLCache(maxsize=3, ttl=0, timer=Timer(0))
    cache[1] = 'one'
    cache[2] = 'two'
    cache[3] = 'three'
    result = list(cache)
    assert result == []

def test_iter_with_negative_ttl():
    """Iteration with negative TTL (items already expired)."""
    cache = TTLCache(maxsize=3, ttl=-1, timer=Timer(0))
    cache[1] = 'one'
    cache[2] = 'two'
    cache[3] = 'three'
    result = list(cache)
    assert result == []

def test_iter_empty_then_add():
    """Iteration of empty cache then adding items."""
    cache = TTLCache(maxsize=3, ttl=10, timer=Timer(0))
    result1 = list(cache)
    assert result1 == []
    cache[1] = 'one'
    cache[2] = 'two'
    result2 = list(cache)
    assert set(result2) == {1, 2}
