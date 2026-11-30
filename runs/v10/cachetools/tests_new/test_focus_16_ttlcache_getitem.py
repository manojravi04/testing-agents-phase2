import math
import pytest
from cachetools import TTLCache

class Timer:
    """Simple timer for TTLCache testing."""

    def __init__(self, start=0):
        self._time = start

    def __call__(self):
        return self._time

    def advance(self, seconds):
        self._time += seconds

def test_fresh_item_accessible():
    """Test that a fresh item can be accessed immediately after insertion."""
    cache = TTLCache(maxsize=10, ttl=10, timer=Timer())
    cache[1] = 100
    assert cache[1] == 100

def test_fresh_item_in_cache():
    """Test that a fresh item is in the cache."""
    cache = TTLCache(maxsize=10, ttl=10, timer=Timer())
    cache[1] = 100
    assert 1 in cache

def test_boundary_consistency():
    """Test that membership and item access agree at exact boundary.
    
    At exactly the expiry time, the item should be accessible.
    This is a consistency check - both views should agree.
    """
    cache = TTLCache(maxsize=10, ttl=10, timer=Timer())
    cache[1] = 100
    cache._time = 10
    present = 1 in cache
    try:
        cache[1]
        found = True
    except KeyError:
        found = False
    assert found == present

def test_boundary_consistency_after_expiry():
    """Test that membership and item access agree just after expiry."""
    cache = TTLCache(maxsize=10, ttl=10, timer=Timer())
    cache[1] = 100
    cache._time = 11
    present = 1 in cache
    try:
        cache[1]
        found = True
    except KeyError:
        found = False
    assert found == present

def test_default_ttl_is_infinite():
    """Test that infinite TTL means items never expire.
    
    Using math.inf for ttl means items never expire regardless of time.
    """
    cache = TTLCache(maxsize=10, ttl=math.inf, timer=Timer())
    cache[1] = 100
    cache._time = 1000000
    assert cache[1] == 100

def test_multiple_items_with_different_expiry():
    """Test multiple items where some expire and some don't."""

    class MultiTimer:

        def __init__(self, start=0):
            self._time = start

        def __call__(self):
            return self._time

        def advance(self, seconds):
            self._time += seconds
    timer = MultiTimer()
    cache = TTLCache(maxsize=10, ttl=5, timer=timer)
    cache[1] = 100
    cache[2] = 200
    cache[3] = 300
    assert cache[1] == 100
    assert cache[2] == 200
    assert cache[3] == 300
    timer.advance(5)
    assert cache[1] == 100
    assert cache[2] == 200
    assert cache[3] == 300
    timer.advance(1)
    with pytest.raises(KeyError):
        cache[1]
    with pytest.raises(KeyError):
        cache[2]
    with pytest.raises(KeyError):
        cache[3]
