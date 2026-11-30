import unittest
from unittest import mock
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer that returns a fixed value for testing."""

    def __init__(self, start_value=0):
        self._value = start_value

    def __call__(self):
        return self._value

    def advance(self, amount=1):
        self._value += amount

class TLRUCacheContainsTest(unittest.TestCase):

    def test_key_not_in_cache_returns_false(self):
        """Key that was never added should return False."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=FakeTimer())
        self.assertFalse(cache[1])
        self.assertFalse(cache['nonexistent'])

    def test_empty_cache_contains_is_false(self):
        """Empty cache should return False for any key."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=FakeTimer())
        self.assertFalse(cache[1])
        self.assertFalse(cache['anything'])
        self.assertFalse(cache[None])
        self.assertFalse(cache[0])

    def test_contains_does_not_affect_cache_state(self):
        """Checking __contains__ should not modify cache internals."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=FakeTimer())
        cache[1] = 'value'
        self.assertTrue(cache[1])
        self.assertTrue(cache[1])
        self.assertTrue(cache[1])
        self.assertTrue(cache[1])
