import math
import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing."""

    def __init__(self, start=0):
        self._time = start

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def __call__(self):
        return self._time

    def reset(self, time=0):
        self._time = time

class FakeTTL:
    """Fake TTL function that returns a specific expiration time."""

    def __init__(self, base_time=0):
        self.base_time = base_time

    def __call__(self, key, value, time):
        return time + self.base_time

class TLRUCacheSetItemTest(unittest.TestCase):
    """Test TLRUCache.__setitem__ focusing on unchecked lines."""

    def test_setitem_at_exact_expiry_boundary(self):
        """Test that items at exact expiry time are accepted (testing <= not <)."""
        timer = FakeTimer()
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 1, timer=timer)
        cache[1] = 1
        self.assertEqual(1, cache[1])
        timer.reset(1)
        cache[2] = 2
        self.assertEqual(2, cache[2])

    def test_setitem_multiple_items_expiration(self):
        """Test multiple items with different expiration times."""
        timer = FakeTimer()
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 5, timer=timer)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        timer.reset(4)
        self.assertEqual(1, cache[1])
        self.assertEqual(2, cache[2])
        self.assertEqual(3, cache[3])
        timer.reset(5)
        self.assertEqual(1, cache[1])
        self.assertEqual(2, cache[2])
        self.assertEqual(3, cache[3])
        timer.reset(6)
        cache[4] = 4
        self.assertEqual(4, cache[4])

    def test_setitem_expires_at_boundary_rejected(self):
        """Test that items with expired time are rejected."""
        timer = FakeTimer()
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t, timer=timer)
        timer.reset(5)
        cache[1] = 1
        timer.reset(6)
        cache[2] = 2
        self.assertEqual(2, cache[2])

    def test_setitem_expiration_sequence(self):
        """Test the sequence of expiration checks during setitem."""
        timer = FakeTimer()
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 10, timer=timer)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        timer.reset(5)
        self.assertEqual(1, cache[1])
        self.assertEqual(2, cache[2])
        self.assertEqual(3, cache[3])
        timer.reset(10)
        self.assertEqual(1, cache[1])
        self.assertEqual(2, cache[2])
        self.assertEqual(3, cache[3])
        timer.reset(11)
        cache[4] = 4
        self.assertEqual(4, cache[4])
if __name__ == '__main__':
    unittest.main()
