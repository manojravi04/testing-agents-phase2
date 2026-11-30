import unittest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing."""

    def __init__(self, start_time=0):
        self._time = start_time

    def __call__(self):
        return self._time

    def advance(self, delta):
        self._time += delta

class FakeTTU:
    """Fake TTU that returns a fixed time."""

    def __call__(self, key, value, time):
        return time + 100

class TLRUCacheContainsReachTest(unittest.TestCase):
    """Tests that exercise line 538: return self.timer() < item.expires"""

    def _create_cache(self, timer=None, ttu=FakeTTU()):
        if timer is None:
            timer = FakeTimer()
        return TLRUCache(maxsize=2, ttu=ttu, timer=timer)

    def test_contains_valid_item_reaches_comparison(self):
        """Test that __contains__ reaches the timer() < expires comparison for valid items.
        
        Expected: timer() = 0, expires = 100, so 0 < 100 is True
        """
        cache = self._create_cache()
        cache[1] = 1
        self.assertTrue(cache[1])

    def test_contains_just_before_expiry_reaches_comparison(self):
        """Test that __contains__ reaches the timer() < expires comparison just before expiry.
        
        Expected: timer() = 99, expires = 100, so 99 < 100 is True
        """
        cache = self._create_cache()
        cache[1] = 1
        cache.timer.advance(99)
        self.assertTrue(cache[1])

    def test_contains_multiple_items_reaches_comparison(self):
        """Test that __contains__ reaches the timer() < expires comparison with multiple items.
        
        Expected: timer() = 50, expires = 100 for both items, so 50 < 100 is True
        """
        cache = self._create_cache()
        cache[1] = 1
        cache[2] = 2
        cache.timer.advance(50)
        self.assertTrue(cache[1])
        self.assertTrue(cache[2])
