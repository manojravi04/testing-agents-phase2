import math
import unittest
from cachetools import TLRUCache

class Timer:
    """Fake timer for testing."""

    def __init__(self, start=0):
        self._time = start

    def __call__(self):
        return self._time

    def advance(self, delta):
        self._time += delta

class TLRUTestCache(TLRUCache):
    """TLRUCache with infinite TTL for simple testing."""

    def default_ttu(self, _key, _value, _time):
        return math.inf

    def __init__(self, maxsize, ttu=default_ttu, **kwargs):
        TLRUCache.__init__(self, maxsize, ttu, timer=Timer(), **kwargs)

class TLRUCacheGetItemTest(unittest.TestCase):
    """Tests for TLRUCache.__getitem__ focusing on expired and missing keys."""

    def test_missing_key_raises_keyerror(self):
        """Missing key should raise KeyError via __missing__."""
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 1, timer=Timer())
        with self.assertRaises(KeyError):
            cache[999]

    def test_not_expired_returns_value(self):
        """Key that exists and is not expired should return value."""
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 10, timer=Timer())
        cache[1] = 'value'
        self.assertEqual(0, cache.timer())
        self.assertEqual('value', cache[1])

    def test_not_expired_key_remains_in_cache(self):
        """After accessing valid key, it should remain in cache."""
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 10, timer=Timer())
        cache[1] = 'value'
        self.assertEqual(0, cache.timer())
        value = cache[1]
        self.assertEqual('value', value)
        with self.assertRaises(KeyError):
            cache[999]
if __name__ == '__main__':
    unittest.main()
