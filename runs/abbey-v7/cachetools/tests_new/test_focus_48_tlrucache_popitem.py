import pytest
from cachetools import TLRUCache
from unittest import mock
import math

class FakeTimer:
    """Fake timer that returns a fixed time value."""

    def __init__(self, initial=0):
        self._time = initial

    def __call__(self):
        return self._time

    def __enter__(self):
        return self._time

    def __exit__(self, *args):
        pass

class TLRUTestCache(TLRUCache):
    """Test cache with infinite TTL by default."""

    def __init__(self, maxsize, **kwargs):
        TLRUCache.__init__(self, maxsize, ttu=lambda k, v, t: math.inf, timer=FakeTimer(), **kwargs)

class TLRUTestCacheWithTTL(TLRUCache):
    """Test cache with finite TTL of 1 second."""

    def __init__(self, maxsize, **kwargs):
        TLRUCache.__init__(self, maxsize, ttu=lambda k, v, t: t + 1, timer=FakeTimer(), **kwargs)

def test_popitem_returns_key_value():
    """Test popitem returns the (key, value) pair."""
    cache = TLRUTestCache(maxsize=2)
    cache[1] = 100
    key, value = cache.popitem()
    assert key == 1
    assert value == 100

def test_popitem_removes_item_from_cache():
    """Test popitem removes the item from cache."""
    cache = TLRUTestCache(maxsize=2)
    cache[1] = 100
    cache[2] = 200
    key, value = cache.popitem()
    assert key == 1
    assert value == 100
    assert len(cache) == 1
    assert 2 in cache

def test_popitem_with_ttu_expiration():
    """Test popitem returns non-expired item when some items expired."""
    cache = TLRUTestCacheWithTTL(maxsize=2)
    cache[1] = 100
    cache[2] = 200
    cache.timer._time = 2
    key, value = cache.popitem()
    assert key in [1, 2]
    assert value in [100, 200]
    assert len(cache) == 1

def test_popitem_multiple_items_order():
    """Test popitem returns items in LRU order."""
    cache = TLRUTestCache(maxsize=3)
    cache[1] = 100
    cache[2] = 200
    cache[3] = 300
    key1, value1 = cache.popitem()
    key2, value2 = cache.popitem()
    key3, value3 = cache.popitem()
    assert key1 == 1
    assert value1 == 100
    assert key2 == 2
    assert value2 == 200
    assert key3 == 3
    assert value3 == 300
    assert len(cache) == 0
