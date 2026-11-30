import pytest
from cachetools import TTLCache

class FakeTimer:
    """Fake timer for testing TTLCache with controlled time."""

    def __init__(self, start_time=0):
        self._time = start_time

    def __call__(self):
        return self._time

    def advance(self, delta):
        self._time += delta

def test_delitem_not_expired():
    """Test deleting an item that hasn't expired."""
    timer = FakeTimer()
    cache = TTLCache(maxsize=3, ttl=10, timer=timer)
    cache[1] = 'value1'
    timer._time = 0
    del cache[1]
    assert 1 not in cache
    assert len(cache) == 0

def test_delitem_at_exact_expiry():
    """Test deleting an item at exactly the expiry time (boundary case)."""
    timer = FakeTimer()
    cache = TTLCache(maxsize=3, ttl=10, timer=timer)
    cache[1] = 'value1'
    timer._time = 10
    del cache[1]
    assert 1 not in cache
    assert len(cache) == 0

def test_delitem_nonexistent():
    """Test deleting a key that was never added to cache."""
    timer = FakeTimer()
    cache = TTLCache(maxsize=3, ttl=10, timer=timer)
    with pytest.raises(KeyError):
        del cache[1]

def test_delitem_from_cache_with_multiple_items():
    """Test deleting one item from a cache with multiple items."""
    timer = FakeTimer()
    cache = TTLCache(maxsize=3, ttl=10, timer=timer)
    cache[1] = 'value1'
    cache[2] = 'value2'
    cache[3] = 'value3'
    timer._time = 0
    del cache[2]
    assert len(cache) == 2
    assert 1 in cache
    assert 3 in cache
    assert 2 not in cache

def test_delitem_empty_cache():
    """Test deleting from an empty cache."""
    timer = FakeTimer()
    cache = TTLCache(maxsize=3, ttl=10, timer=timer)
    with pytest.raises(KeyError):
        del cache[1]

def test_delitem_boundary_just_before_expiry():
    """Test deleting item just before the expiry time."""
    timer = FakeTimer()
    cache = TTLCache(maxsize=3, ttl=10, timer=timer)
    cache[1] = 'value1'
    timer._time = 9
    timer.advance(1)
    del cache[1]
    assert 1 not in cache
    assert len(cache) == 0
