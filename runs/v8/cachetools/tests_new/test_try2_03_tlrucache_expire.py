import math
import pytest
from unittest import mock
import cachetools
from cachetools import TLRUCache, Cache, TTLCache

class Timer:
    """Simple timer that tracks elapsed time."""

    def __init__(self, start=0):
        self._time = start

    def __call__(self):
        return self._time

class TLRUTestCache(TLRUCache):

    def default_ttu(_key, _value, _time):
        return math.inf

    def __init__(self, maxsize, ttu=default_ttu, **kwargs):
        TLRUCache.__init__(self, maxsize, ttu, timer=Timer(), **kwargs)

def test_expire_with_time_parameter_provided():
    """Test that expire() uses the provided time parameter instead of timer()."""
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=Timer())
    cache[1] = 1
    cache[2] = 2
    expired = cache.expire(time=100)
    assert expired == []
    assert len(cache) == 2

def test_expire_empty_cache():
    """Test that expire() on an empty cache returns nothing."""
    cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 10, timer=Timer())
    assert len(cache) == 0
    expired = cache.expire()
    assert expired == []

def test_expire_with_time_parameter_older_than_now():
    """Test that expire() with explicit time parameter works correctly."""
    cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 5, timer=Timer(start=10))
    cache[1] = 100
    cache[2] = 200
    expired = cache.expire(time=12)
    assert expired == []
    assert len(cache) == 2
    expired = cache.expire(time=16)
    assert expired == [(1, 100), (2, 200)]
    assert len(cache) == 0
