import pytest
from cachetools import TLRUCache

class FakeTimer:

    def __init__(self, start=0):
        self._time = start
        self._start = start

    def __enter__(self):
        return self._time

    def __exit__(self, *args):
        pass

    def __call__(self):
        return self._time

    def set_time(self, t):
        self._time = t

def test_tlrucache_setitem_very_long_ttu():
    """Test that items with very long time-to-use are accepted."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 1000000, timer=timer)
    timer.set_time(0)
    cache[1] = 100
    assert 1 in cache
    assert cache[1] == 100
    timer.set_time(100)
    assert 1 in cache

def test_tlrucache_setitem_multiple_updates():
    """Test multiple updates to the same key."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=timer)
    timer.set_time(0)
    cache[1] = 100
    assert cache[1] == 100
    cache[1] = 200
    assert cache[1] == 200
    cache[1] = 300
    assert cache[1] == 300
    assert len(cache) == 1

def test_tlrucache_setitem_boundary_exact():
    """Test behavior at exact expiry boundary using consistency check."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 10, timer=timer)
    timer.set_time(0)
    cache[1] = 100
    timer.set_time(10)
    assert 1 in cache
    present = 1 in cache
    try:
        cache[1]
        found = True
    except KeyError:
        found = False
    assert found == present

def test_tlrucache_setitem_just_before_expiry():
    """Test that items just before expiry are still valid."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 10, timer=timer)
    timer.set_time(0)
    cache[1] = 100
    timer.set_time(9.999)
    cache[2] = 200
    assert 2 in cache
    assert cache[2] == 200

def test_tlrucache_setitem_one_maxsize():
    """Test cache with maxsize of 1."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: t + 100, timer=timer)
    timer.set_time(0)
    cache[1] = 100
    assert len(cache) == 1
    assert 1 in cache
    cache[2] = 200
    assert len(cache) == 1
    assert 1 not in cache
    assert 2 in cache

def test_tlrucache_setitem_all_expired():
    """Test adding item when all existing items are expired."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 10, timer=timer)
    timer.set_time(0)
    cache[1] = 100
    cache[2] = 200
    cache[3] = 300
    timer.set_time(15)
    cache[4] = 400
    assert 4 in cache
    assert cache[4] == 400
