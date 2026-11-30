import pytest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing TLRUCache."""

    def __init__(self, start=0):
        self._time = start

    def __enter__(self):
        return self._time

    def __exit__(self, *args):
        pass

    def __call__(self):
        return self._time

    def __iter__(self):
        return iter([])

    def __next__(self):
        raise StopIteration

def test_iter_returns_valid_non_expired_items():
    """Test that __iter__ returns keys of valid (non-expired, non-removed) items."""
    timer = FakeTimer(start=0)
    cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: 10, timer=timer)
    cache[1] = 1
    cache[2] = 2
    keys = list(cache)
    assert keys == [1, 2], 'Should return keys of valid items at time 0'

def test_iter_excludes_expired_items():
    """Test that __iter__ excludes items that have expired."""
    timer = FakeTimer(start=0)
    cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: 2, timer=timer)
    cache[1] = 1
    cache[2] = 2
    timer._time = 3
    keys = list(cache)
    assert keys == [], 'Should return no keys when all items expired'

def test_iter_excludes_removed_items():
    """Test that __iter__ excludes removed items."""
    timer = FakeTimer(start=0)
    cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: 10, timer=timer)
    cache[1] = 1
    del cache[1]
    cache[2] = 2
    keys = list(cache)
    assert keys == [2], 'Should return only non-removed keys'

def test_iter_at_exact_expiry_boundary():
    """Test behavior at exact expiry boundary (time == expires)."""
    timer = FakeTimer(start=0)
    cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: 5, timer=timer)
    cache[1] = 1
    timer._time = 5
    keys = list(cache)
    assert keys == [], 'Item should be excluded at exact expiry time'

def test_iter_with_mixed_expiry_status():
    """Test with items at different expiry times."""
    timer = FakeTimer(start=0)
    cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: 10, timer=timer)
    cache[1] = 1
    cache[2] = 2
    timer._time = 5
    keys = list(cache)
    assert keys == [1, 2], 'Both items should be valid at time 5'
    timer._time = 15
    keys = list(cache)
    assert keys == [], 'Both items should be expired at time 15'

def test_iter_empty_cache():
    """Test iteration on empty cache."""
    timer = FakeTimer(start=0)
    cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: 10, timer=timer)
    keys = list(cache)
    assert keys == [], 'Empty cache should return no keys'

def test_iter_order_preserved():
    """Test that iteration order is consistent with insertion order."""
    timer = FakeTimer(start=0)
    cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: 10, timer=timer)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    keys = list(cache)
    assert keys == [1, 2, 3], 'Should maintain insertion order for valid items'
