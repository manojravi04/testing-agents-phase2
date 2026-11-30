import math
import pytest
from cachetools import TTLCache

class Timer:
    """Fake timer for testing."""

    def __init__(self, initial=0):
        self._time = initial

    def __call__(self):
        return self._time

class TTLTestCache(TTLCache):

    def __init__(self, maxsize, ttl=math.inf, **kwargs):
        TTLCache.__init__(self, maxsize, ttl=ttl, timer=Timer(), **kwargs)

def test_existing_key_not_expired_returns_true():
    """Test that __contains__ returns True for existing, non-expired keys."""
    cache = TTLTestCache(maxsize=10, ttl=10)
    cache[1] = 'value1'
    assert 1 in cache

def test_empty_cache_contains():
    """Test __contains__ on empty cache."""
    cache = TTLTestCache(maxsize=10, ttl=10)
    assert 1 not in cache
    assert 'string' not in cache
    assert 0 not in cache
