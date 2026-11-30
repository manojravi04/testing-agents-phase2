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

def test_tlrucache_setitem_at_exact_expiry():
    """Test that items at exactly the expiry time are still accepted."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 10, timer=timer)
    timer.set_time(0)
    cache[1] = 100
    assert 1 in cache
    assert cache[1] == 100
    timer.set_time(10)
    cache[2] = 200
    assert 2 in cache
    assert cache[2] == 200

def test_tlrucache_setitem_empty_cache():
    """Test adding first item to an empty cache."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=timer)
    timer.set_time(0)
    cache[1] = 100
    assert len(cache) == 1
    assert 1 in cache
    assert cache[1] == 100

def test_tlrucache_setitem_cache_full():
    """Test adding item when cache is at maxsize."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=timer)
    timer.set_time(0)
    cache[1] = 100
    cache[2] = 200
    assert len(cache) == 2
    assert 1 in cache
    assert 2 in cache
    cache[3] = 300
    assert len(cache) == 2
    assert 3 in cache
    assert 1 not in cache
    assert 2 in cache
    assert cache[3] == 300

def test_tlrucache_setitem_update_existing():
    """Test updating an existing item in the cache."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=timer)
    timer.set_time(0)
    cache[1] = 100
    assert cache[1] == 100
    cache[1] = 150
    assert cache[1] == 150
    assert len(cache) == 1

def test_tlrucache_setitem_expires_before_insert():
    """Test item that expires before insertion time."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t - 5, timer=timer)
    timer.set_time(10)
    cache[1] = 100
    assert 1 not in cache
