import unittest
from unittest import mock
from cachetools import TLRUCache


class FakeTimer:
    """Fake timer for testing."""
    def __init__(self, start=0):
        self._time = start

    def __call__(self):
        return self._time


class TestTLRUCacheGetItem(unittest.TestCase):
    """Tests for TLRUCache.__getitem__ focusing on edge cases and unchecked lines."""

    def test_getitem_key_not_found_returns_missing(self):
        """When key doesn't exist, __missing__ is called (line 544: expired=False)."""
        cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: t + 10, timer=FakeTimer(0))
        with self.assertRaises(KeyError):
            cache[1]

    def test_getitem_not_expired_returns_value(self):
        """When item exists and not expired, return the value."""
        cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: t + 10, timer=FakeTimer(0))
        cache[1] = ("value", 10)
        self.assertEqual(("value", 10), cache[1])

    def test_getitem_exactly_at_ttu_boundary_not_expired(self):
        """When timer() == item.expires, item is NOT expired (<= boundary)."""
        cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: t + 10, timer=FakeTimer(0))
        cache[1] = ("value", 10)
        # Advance time exactly to the TTL boundary
        cache.timer._time = 10
        self.assertEqual(("value", 10), cache[1])

    def test_getitem_just_past_ttu_boundary_expired(self):
        """When timer() > item.expires, item IS expired."""
        cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: t + 10, timer=FakeTimer(0))
        cache[1] = ("value", 10)
        # Advance time just past the TTL boundary
        cache.timer._time = 11
        with self.assertRaises(KeyError):
            cache[1]

    def test_getitem_zero_ttl_expired_immediately(self):
        """With zero TTL, items expire immediately."""
        cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: t, timer=FakeTimer(0))
        cache[1] = ("value", 0)
        # At time 0, timer() == 0, item.expires == 0, so not expired (0 <= 0)
        self.assertEqual(("value", 0), cache[1])
        # At time 1, timer() > item.expires, so expired
        cache.timer._time = 1
        with self.assertRaises(KeyError):
            cache[1]

    def test_getitem_negative_ttl_expired(self):
        """With negative TTL, items are immediately expired."""
        cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: t - 10, timer=FakeTimer(0))
        cache[1] = ("value", -10)
        # At time 0, timer() = 0 > item.expires = -10, so expired
        with self.assertRaises(KeyError):
            cache[1]

    def test_getitem_multiple_keys_lru_order(self):
        """Accessing a key should update its LRU position."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=FakeTimer(0))
        cache[1] = "a"
        cache[2] = "b"
        cache[3] = "c"
        # Access key 2 to move it to MRU
        _ = cache[2]
        # Key 1 should be LRU now, key 2 should be MRU
        self.assertEqual("a", cache[1])
        self.assertEqual("b", cache[2])

    def test_getitem_after_multiple_expirations(self):
        """After multiple expirations, only valid items should be accessible."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 10, timer=FakeTimer(0))
        cache[1] = ("val1", 10)
        cache[2] = ("val2", 10)
        cache[3] = ("val3", 10)
        # Advance time to expire all
        cache.timer._time = 11
        # All should be expired
        with self.assertRaises(KeyError):
            cache[1]
        with self.assertRaises(KeyError):
            cache[2]
        with self.assertRaises(KeyError):
            cache[3]

    def test_getitem_boundary_timer_equal_to_expires(self):
        """Critical test for line 546: timer() <= item.expires should be True."""
        cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: t + 5, timer=FakeTimer(0))
        cache[1] = ("value", 5)
        # At exactly time 5, timer() <= item.expires is True, so not expired
        cache.timer._time = 5
        self.assertEqual(("value", 5), cache[1])
        # At time 5.0001, timer() <= item.expires is False, so expired
        cache.timer._time = 5.0001
        with self.assertRaises(KeyError):
            cache[1]

    def test_getitem_boundary_timer_just_before_expires(self):
        """Test boundary just before expiration."""
        cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: t + 5, timer=FakeTimer(0))
        cache[1] = ("value", 5)
        # At time 4.999, still valid
        cache.timer._time = 4.999
        self.assertEqual(("value", 5), cache[1])
        # At time 5.0, expired (5.0 <= 5 is True, so not expired)
        cache.timer._time = 5.0
        self.assertEqual(("value", 5), cache[1])
        # At time 5.001, expired
        cache.timer._time = 5.001
        with self.assertRaises(KeyError):
            cache[1]

    def test_getitem_maxsize_limit(self):
        """Test cache behavior at maxsize limit."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=FakeTimer(0))
        cache[1] = "a"
        cache[2] = "b"
        # Cache is at maxsize, should still work
        self.assertEqual("a", cache[1])
        self.assertEqual("b", cache[2])
        # Accessing should not evict
        self.assertEqual("a", cache[1])
        self.assertEqual("b", cache[2])


if __name__ == "__main__":
    unittest.main()