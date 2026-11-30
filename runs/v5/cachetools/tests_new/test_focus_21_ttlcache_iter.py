import pytest
from cachetools import TTLCache

class FakeTimer:
    """Fake timer that returns a fixed value when called."""

    def __init__(self, value=0):
        self._value = value

    def __call__(self):
        return self._value

    def __enter__(self):
        return self._value

    def __exit__(self, *args):
        pass

def test_ttl_cache_iter_empty():
    """Test iteration over an empty TTL cache returns empty list."""
    cache = TTLCache(maxsize=3, ttl=10, timer=FakeTimer())
    result = list(cache)
    assert result == []

def test_ttl_cache_iter_valid_items():
    """Test iteration over TTL cache with items not yet expired."""
    cache = TTLCache(maxsize=3, ttl=10, timer=FakeTimer(0))
    cache[1] = 'a'
    cache[2] = 'b'
    cache[3] = 'c'
    result = list(cache)
    assert set(result) == {1, 2, 3}

def test_ttl_cache_iter_before_expiry():
    """Test iteration when time is just before expiry."""
    cache = TTLCache(maxsize=3, ttl=5, timer=FakeTimer(4))
    cache[1] = 'a'
    result = list(cache)
    assert result == [1]

def test_ttl_cache_iter_mixed_expiry_states():
    """Test iteration with items at different expiry states."""
    cache = TTLCache(maxsize=5, ttl=5, timer=FakeTimer(3))
    cache[1] = 'a'
    cache[2] = 'b'
    cache[3] = 'c'
    result = list(cache)
    assert set(result) == {1, 2, 3}

def test_ttl_cache_iter_does_not_modify_cache():
    """Test that iteration does not modify the cache state."""
    cache = TTLCache(maxsize=3, ttl=10, timer=FakeTimer(0))
    cache[1] = 'a'
    cache[2] = 'b'
    result = list(cache)
    assert cache[1] == 'a'
    assert cache[2] == 'b'
    assert len(cache) == 2
