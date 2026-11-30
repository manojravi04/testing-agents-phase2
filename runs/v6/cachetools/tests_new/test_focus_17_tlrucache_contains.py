import unittest
from cachetools import TLRUCache

class Timer:
    """Mock timer that returns a controlled value."""

    def __init__(self, initial=0):
        self.value = initial

    def __call__(self):
        return self.value

class TLRUCacheTest(unittest.TestCase):
    """Tests for TLRUCache.__contains__ method."""

    def test_contains_valid_key(self):
        """Test that a valid non-expired key returns True."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 1000, timer=Timer(0))
        cache[1] = 1
        self.assertIn(1, cache)

    def test_contains_missing_key(self):
        """Test that a missing key returns False."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 1000, timer=Timer(0))
        self.assertNotIn(2, cache)

    def test_contains_just_before_expiry(self):
        """Test that key is in cache just before expiry."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=Timer(99))
        cache[1] = 1
        self.assertIn(1, cache)

    def test_contains_with_larger_ttu(self):
        """Test that key remains in cache with larger TTU."""
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 1000, timer=Timer(500))
        cache[1] = 1
        self.assertIn(1, cache)

    def test_contains_multiple_operations(self):
        """Test __contains__ after multiple cache operations."""
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 1000, timer=Timer(0))
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        self.assertIn(1, cache)
        self.assertIn(2, cache)
        self.assertIn(3, cache)
