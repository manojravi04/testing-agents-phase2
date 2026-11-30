import pytest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing."""

    def __init__(self, start=0):
        self._time = start

    def __enter__(self):
        return self._time

    def __exit__(self, *args):
        pass

    def __call__(self):
        return self._time

def test_delitem_with_maxsize_one():
    """Test deleting from a cache with maxsize=1."""
    timer = FakeTimer(0)
    cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: t + 100, timer=timer)
    cache[1] = 'value1'
    del cache[1]
    assert 1 not in cache
    assert len(cache) == 0

def test_delitem_cache_at_maxsize_after_deletion():
    """Test that cache can accept new items after deletion."""
    timer = FakeTimer(0)
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=timer)
    cache[1] = 'value1'
    cache[2] = 'value2'
    assert len(cache) == 2
    del cache[1]
    assert len(cache) == 1
    cache[3] = 'value3'
    assert len(cache) == 2
    assert 3 in cache
    assert 2 in cache

def test_delitem_with_float_expiration():
    """Test deletion with float-based expiration times."""
    timer = FakeTimer(0.0)
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 0.5, timer=timer)
    cache[1] = 'value1'
    del cache[1]
    assert 1 not in cache

def test_delitem_with_zero_expiration():
    """Test deletion when item expires immediately (ttu=0)."""
    timer = FakeTimer(0)
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t, timer=timer)
    cache[1] = 'value1'
    del cache[1]
    assert 1 not in cache

def test_delitem_negative_expiration():
    """Test deletion when item has already expired (negative ttu)."""
    timer = FakeTimer(0)
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t - 5, timer=timer)
    cache[1] = 'value1'
    with pytest.raises(KeyError):
        del cache[1]

def test_delitem_after_timer_advances_during_operations():
    """Test that timer state is captured at deletion time."""
    timer = FakeTimer(0)
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=timer)
    cache[1] = 'value1'
    timer._time = 5
    del cache[1]
    assert 1 not in cache
    with pytest.raises(KeyError):
        del cache[1]
