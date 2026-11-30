import math
import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer that returns a specific value."""

    def __init__(self, value):
        self.value = value

    def __call__(self):
        return self.value

class TLRUTestCache(TLRUCache):

    def default_ttu(_key, _value, _time):
        return 10

    def __init__(self, maxsize, ttu=default_ttu, **kwargs):
        TLRUCache.__init__(self, maxsize, ttu, timer=FakeTimer(0), **kwargs)

class TestTLRUCacheContains(unittest.TestCase):
    """Test TLRUCache.__contains__ method focusing on boundary conditions."""

    def test_existing_key_returns_true(self):
        """A key that exists and hasn't expired should be in the cache."""
        cache = TLRUTestCache(maxsize=10)
        cache[1] = 'value'
        self.assertTrue(cache[1])

    def test_key_just_before_expiration_returns_true(self):
        """A key just before its expiration time should be in the cache."""
        cache = TLRUTestCache(maxsize=10)
        cache[1] = 'value'
        cache._FakeTimer__value = 9
        self.assertTrue(cache[1])
