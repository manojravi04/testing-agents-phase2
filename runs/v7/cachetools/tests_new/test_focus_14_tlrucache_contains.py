import unittest
from cachetools import TLRUCache


class MockTimer:
    """A mock timer that returns a configurable value."""
    def __init__(self, start=0):
        self._time = start
    
    def __call__(self):
        return self._time
    
    def advance(self, delta):
        self._time += delta


class MockTTU:
    """A mock ttu function that returns time + ttl."""
    def __init__(self, ttl):
        self._ttl = ttl
    
    def __call__(self, key, value, time):
        return time + self._ttl


class TLRUCacheContainsTest(unittest.TestCase):
    """Tests for TLRUCache.__contains__ focusing on expiration boundaries."""

    def test_contains_with_fresh_item(self):
        """Item added and checked immediately should be present."""
        timer = MockTimer(0)
        cache = TLRUCache(maxsize=10, ttu=MockTTU(100), timer=timer)
        cache[1] = "value1"
        self.assertIn(1, cache)
        # Item should still be in cache at time 0
        self.assertEqual(list(cache), [1])

    def test_contains_at_exact_expiry_returns_false(self):
        """Item at exactly expiry time should NOT be in cache."""
        timer = MockTimer(0)
        cache = TLRUCache(maxsize=10, ttu=MockTTU(5), timer=timer)
        cache[1] = "value1"
        timer.advance(5)  # Now timer() == expires (0 + 5 = 5)
        self.assertNotIn(1, cache)
        # The key line: timer() < expires => 5 < 5 => False
        # This tests the boundary case where < should fail

    def test_contains_just_before_expiry_returns_true(self):
        """Item just before expiry should be in cache."""
        timer = MockTimer(0)
        cache = TLRUCache(maxsize=10, ttu=MockTTU(5), timer=timer)
        cache[1] = "value1"
        timer.advance(4)  # timer() = 4, expires = 5, so 4 < 5 => True
        self.assertIn(1, cache)

    def test_contains_just_after_expiry_returns_false(self):
        """Item just after expiry should NOT be in cache."""
        timer = MockTimer(0)
        cache = TLRUCache(maxsize=10, ttu=MockTTU(5), timer=timer)
        cache[1] = "value1"
        timer.advance(6)  # timer() = 6, expires = 5, so 6 < 5 => False
        self.assertNotIn(1, cache)

    def test_contains_empty_cache(self):
        """Empty cache should not contain any key."""
        timer = MockTimer(0)
        cache = TLRUCache(maxsize=10, ttu=MockTTU(100), timer=timer)
        self.assertNotIn(1, cache)
        self.assertNotIn("any", cache)
        self.assertNotIn(0, cache)

    def test_contains_nonexistent_key(self):
        """Key never added should return False."""
        timer = MockTimer(0)
        cache = TLRUCache(maxsize=10, ttu=MockTTU(100), timer=timer)
        cache[1] = "value1"
        # Key 2 was never added
        self.assertNotIn(2, cache)

    def test_contains_multiple_items_partial_expiry(self):
        """Multiple items with different expiry states."""
        timer = MockTimer(0)
        cache = TLRUCache(maxsize=10, ttu=MockTTU(10), timer=timer)
        cache[1] = "v1"
        cache[2] = "v2"
        cache[3] = "v3"
        # All items fresh
        self.assertIn(1, cache)
        self.assertIn(2, cache)
        self.assertIn(3, cache)
        
        timer.advance(5)  # All still fresh (expires at 10)
        self.assertIn(1, cache)
        self.assertIn(2, cache)
        self.assertIn(3, cache)
        
        timer.advance(5)  # Now timer=10, all expired (10 < 10 is False)
        self.assertNotIn(1, cache)
        self.assertNotIn(2, cache)
        self.assertNotIn(3, cache)

    def test_contains_with_different_ttu(self):
        """Cache with custom ttu values."""
        timer = MockTimer(0)
        cache = TLRUCache(maxsize=5, ttu=MockTTU(3), timer=timer)
        cache[1] = "value1"
        # Item expires at time 3
        self.assertIn(1, cache)
        timer.advance(3)  # At expiry
        self.assertNotIn(1, cache)
        timer.advance(1)  # Past expiry
        self.assertNotIn(1, cache)

    def test_contains_preserves_state_after_check(self):
        """__contains__ should not modify cache state."""
        timer = MockTimer(0)
        cache = TLRUCache(maxsize=10, ttu=MockTTU(100), timer=timer)
        cache[1] = "v1"
        cache[2] = "v2"
        # Check containment (should not reorder or modify)
        _ = 1 in cache
        _ = 2 in cache
        # State should be unchanged
        self.assertEqual(list(cache), [1, 2])
        self.assertEqual(len(cache), 2)

    def test_contains_with_zero_ttu(self):
        """Item with zero ttu expires immediately."""
        timer = MockTimer(0)
        cache = TLRUCache(maxsize=10, ttu=MockTTU(0), timer=timer)
        cache[1] = "value1"
        # Item expires at time 0
        timer.advance(0)  # timer() = 0, expires = 0, so 0 < 0 is False
        self.assertNotIn(1, cache)

    def test_contains_with_large_ttu(self):
        """Item with very large ttu stays fresh for long."""
        timer = MockTimer(0)
        cache = TLRUCache(maxsize=10, ttu=MockTTU(1000000), timer=timer)
        cache[1] = "value1"
        timer.advance(1000)  # Still far from expiry
        self.assertIn(1, cache)
        timer.advance(999000)  # Now timer=1000000, expires=1000000
        self.assertNotIn(1, cache)
        timer.advance(1)  # Past expiry
        self.assertNotIn(1, cache)