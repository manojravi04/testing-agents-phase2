import pytest
from cachetools import TTLCache

class FixedTimer:
    """Fake timer that returns a fixed value when called or used as context manager."""

    def __init__(self, value):
        self.value = value

    def __call__(self):
        """Called when timer is used as a function."""
        return self.value

    def __enter__(self):
        """Called when timer is used as a context manager."""
        return self.value

    def __exit__(self, *args):
        """Exit context manager."""
        pass

def test_iter_empty_cache():
    """Test iteration over an empty cache returns nothing."""
    cache = TTLCache(maxsize=3, ttl=10, timer=FixedTimer(0))
    assert list(cache) == []

def test_iter_single_item_valid():
    """Test iteration with single item that is still valid."""
    timer = FixedTimer(0)
    cache = TTLCache(maxsize=1, ttl=10, timer=timer)
    cache[1] = 'a'
    result = list(cache)
    assert result == [1]

def test_iter_mixed_valid_and_expired():
    """Test iteration with mix of valid and expired items."""
    timer = FixedTimer(5)
    cache = TTLCache(maxsize=5, ttl=10, timer=timer)
    cache[1] = 'a'
    cache[2] = 'b'
    cache[3] = 'c'
    cache[4] = 'd'
    cache[5] = 'e'
    result = list(cache)
    assert set(result) == {1, 2, 3, 4, 5}

def test_iter_boundary_just_before_expiry():
    """Test iteration just before expiration boundary."""
    timer = FixedTimer(9)
    cache = TTLCache(maxsize=3, ttl=10, timer=timer)
    cache[1] = 'a'
    result = list(cache)
    assert result == [1]
