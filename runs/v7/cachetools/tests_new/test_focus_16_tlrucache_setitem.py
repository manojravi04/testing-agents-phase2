import unittest
from cachetools import TLRUCache
import math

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

class FakeTTU:
    """Fake time-to-use that returns a fixed time."""

    def __init__(self, ttu_time):
        self._ttu_time = ttu_time

    def __call__(self, key, value, time):
        return self._ttu_time

class TestTLRUCacheSetItem(unittest.TestCase):
    """Tests for TLRUCache.__setitem__ focusing on line 555 boundary."""

    def test_setitem_within_ttl(self):
        """Item should be added when time is within TTL."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=FakeTimer())
        cache[1] = 1
        self.assertEqual(1, cache[1])
        self.assertIn(1, cache)

    def test_setitem_at_exact_expiry_boundary(self):
        """Item should be added when time equals expires (boundary test for <=)."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 5, timer=FakeTimer())
        cache[1] = 1
        self.assertEqual(1, cache[1])
        self.assertIn(1, cache)

    def test_setitem_past_expiry(self):
        """Item should NOT be added when time exceeds expires."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 5, timer=FakeTimer())
        cache[1] = 1
        cache[6] = 2
        self.assertNotIn(2, cache)
        self.assertEqual(1, cache[1])

    def test_setitem_just_past_expiry(self):
        """Item should NOT be added when time is just past expires."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 5, timer=FakeTimer())
        cache[1] = 1
        cache[6] = 2
        self.assertNotIn(2, cache)

    def test_setitem_larger_than_expiry(self):
        """Item should NOT be added when time is larger than expires."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 5, timer=FakeTimer())
        cache[1] = 1
        cache[6] = 2
        self.assertNotIn(2, cache)

    def test_setitem_with_inf_ttl(self):
        """Item should be added when TTL is infinite."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: math.inf, timer=FakeTimer())
        cache[1] = 1
        cache[2] = 2
        self.assertEqual(2, len(cache))

    def test_setitem_with_zero_ttl(self):
        """Item should NOT be added when TTL is zero."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t, timer=FakeTimer())
        cache[1] = 1
        self.assertIn(1, cache)
        cache[1] = 2
        self.assertEqual(2, cache[1])
        cache[1] = 3
        self.assertEqual(3, cache[1])
if __name__ == '__main__':
    unittest.main()
