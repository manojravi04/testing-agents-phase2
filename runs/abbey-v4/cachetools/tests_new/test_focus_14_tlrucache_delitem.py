import unittest
import math
from cachetools import TLRUCache

class Timer:
    """Timer that supports both calling and context manager protocol."""

    def __init__(self, start_time=0):
        self._time = start_time

    def __call__(self):
        return self._time

    def __enter__(self):
        return self._time

    def __exit__(self, *args):
        pass

class FakeTTU:
    """Fake time-to-until function that returns a fixed time."""

    def __init__(self, ttu_value):
        self._ttu_value = ttu_value

    def __call__(self, key, value, time):
        return time + self._ttu_value

class TLRUCacheDelItemTest(unittest.TestCase):
    """Tests for TLRUCache.__delitem__ focusing on unchecked lines."""

    def test_delete_non_expired_item(self):
        """Test deleting a non-expired item succeeds."""
        cache = TLRUCache(maxsize=10, ttu=FakeTTU(100), timer=Timer(0))
        cache[1] = 'value1'
        del cache[1]
        self.assertNotIn(1, cache)

    def test_delete_item_expiring_exactly_now(self):
        """Test deleting item that expires exactly at current time."""
        cache = TLRUCache(maxsize=10, ttu=FakeTTU(100), timer=Timer(100))
        cache[1] = 'value1'
        del cache[1]
        self.assertNotIn(1, cache)

    def test_delete_item_expiring_just_before_now(self):
        """Test deleting item that expires just before current time."""
        cache = TLRUCache(maxsize=10, ttu=FakeTTU(99), timer=Timer(100))
        cache[1] = 'value1'
        with self.assertRaises(KeyError):
            del cache[1]

    def test_delete_item_expiring_just_after_now(self):
        """Test deleting item that expires just after current time."""
        cache = TLRUCache(maxsize=10, ttu=FakeTTU(101), timer=Timer(100))
        cache[1] = 'value1'
        del cache[1]
        self.assertNotIn(1, cache)

    def test_delete_nonexistent_key(self):
        """Test deleting a key that was never added."""
        cache = TLRUCache(maxsize=10, ttu=FakeTTU(100), timer=Timer(0))
        with self.assertRaises(KeyError):
            del cache[1]

    def test_delete_after_multiple_additions(self):
        """Test deleting item after multiple cache operations."""
        cache = TLRUCache(maxsize=5, ttu=FakeTTU(200), timer=Timer(0))
        cache[1] = 'value1'
        cache[2] = 'value2'
        cache[3] = 'value3'
        del cache[2]
        self.assertIn(1, cache)
        self.assertIn(3, cache)
        self.assertNotIn(2, cache)

    def test_delete_with_zero_ttl(self):
        """Test deleting item with zero time-to-until."""
        cache = TLRUCache(maxsize=10, ttu=FakeTTU(0), timer=Timer(0))
        cache[1] = 'value1'
        del cache[1]
        self.assertNotIn(1, cache)

    def test_delete_with_negative_ttl(self):
        """Test deleting item with negative time-to-until (already expired)."""
        cache = TLRUCache(maxsize=10, ttu=FakeTTU(-10), timer=Timer(0))
        cache[1] = 'value1'
        with self.assertRaises(KeyError):
            del cache[1]

    def test_delete_with_very_large_ttl(self):
        """Test deleting item with very large time-to-until."""
        cache = TLRUCache(maxsize=10, ttu=FakeTTU(1000000), timer=Timer(0))
        cache[1] = 'value1'
        del cache[1]
        self.assertNotIn(1, cache)
if __name__ == '__main__':
    unittest.main()
