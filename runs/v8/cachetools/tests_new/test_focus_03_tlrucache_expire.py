import math
import unittest
from unittest import mock
import cachetools
from cachetools import TLRUCache, Cache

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
    """Test that expire() uses the provided time parameter."""
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=Timer())
    cache[1] = 1
    cache[2] = 2
    expired = cache.expire(time=100)
    assert expired == []
    assert len(cache) == 2

def test_expire_empty_cache():
    """Test expire on empty cache."""
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: math.inf, timer=Timer())
    expired = cache.expire()
    assert expired == []
    assert len(cache) == 0
