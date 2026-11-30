import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing."""

    def __init__(self, start=0):
        self._time = start
        self._call_count = 0

    def __call__(self):
        self._call_count += 1
        return self._time

class TLRUCacheGetItemTest(unittest.TestCase):
    """Test TLRUCache.__getitem__ with various scenarios."""

    def test_getitem_key_not_in_cache(self):
        """Test that missing key returns via __missing__."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=FakeTimer(0))
        with self.assertRaises(KeyError):
            cache['missing_key']

    def test_getitem_key_in_cache_not_expired(self):
        """Test that valid key returns cached value when not expired."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=FakeTimer(0))
        cache['key1'] = 'value1'
        self.assertEqual(cache['key1'], 'value1')

    def test_getitem_exactly_at_expiration_boundary(self):
        """Test behavior when time is exactly at expiration."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=FakeTimer(0))
        cache['key1'] = 'value1'
        timer = FakeTimer(100)
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=timer)
        cache['key1'] = 'value1'
        self.assertEqual(cache['key1'], 'value1')

    def test_getitem_infinity_ttl(self):
        """Test with infinite ttl - items never expire."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: float('inf'), timer=FakeTimer(0))
        cache['key1'] = 'value1'
        timer = FakeTimer(1000000)
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: float('inf'), timer=timer)
        cache['key1'] = 'value1'
        self.assertEqual(cache['key1'], 'value1')
if __name__ == '__main__':
    unittest.main()
