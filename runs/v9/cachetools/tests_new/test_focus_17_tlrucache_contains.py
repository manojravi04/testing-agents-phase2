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


class TLRUCacheContainsTest(unittest.TestCase):
    def test_contains_valid_item(self):
        """Test that valid items return True."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=Timer())
        cache[1] = 1
        self.assertTrue(1 in cache)
    
    def test_contains_missing_key(self):
        """Test that missing keys return False."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=Timer())
        self.assertFalse(1 in cache)
    
    def test_contains_expired_item(self):
        """Test that expired items return False."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=Timer())
        cache[1] = 1
        cache.timer.advance(100)  # Now time is 100, expires was 100
        self.assertFalse(1 in cache)
    
    def test_contains_at_expiry_boundary(self):
        """Test boundary: at exactly expiry time, item should be considered expired."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=Timer())
        cache[1] = 1
        # At exactly 100, timer() == expires (100), so 100 < 100 is False
        cache.timer.advance(100)
        self.assertFalse(1 in cache)
    
    def test_contains_not_modified_on_check(self):
        """Test that __contains__ does not modify cache state or reordering."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=Timer())
        cache[1] = 1
        cache[2] = 2
        _ = 1 in cache  # Check should not modify cache
        self.assertEqual(list(cache.keys()), [1, 2])
    
    def test_contains_after_addition(self):
        """Test that items remain valid after checking."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=Timer())
        cache[1] = 1
        self.assertTrue(1 in cache)
        cache[2] = 2
        self.assertTrue(1 in cache)
        self.assertTrue(2 in cache)
    
    def test_contains_multiple_items(self):
        """Test contains with multiple items in cache."""
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100, timer=Timer())
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        self.assertTrue(1 in cache)
        self.assertTrue(2 in cache)
        self.assertTrue(3 in cache)
    
    def test_contains_with_zero_ttl_immediately(self):
        """Test that items with zero TTL are immediately expired."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t, timer=Timer())
        cache[1] = 1
        # ttl = 0, so expires = time + 0 = time = 0
        # timer() = 0, so 0 < 0 is False
        self.assertFalse(1 in cache)
    
    def test_contains_with_positive_ttl(self):
        """Test that items with positive TTL are valid during their lifetime."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 50, timer=Timer())
        cache[1] = 1
        # ttl = 50, so expires = time + 50 = 50
        # timer() = 0, so 0 < 50 is True
        self.assertTrue(1 in cache)
        cache.timer.advance(50)
        # timer() = 50, so 50 < 50 is False
        self.assertFalse(1 in cache)
    
    def test_contains_with_negative_ttl(self):
        """Test that items with negative TTL are immediately expired."""
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t - 50, timer=Timer())
        cache[1] = 1
        # ttl = -50, so expires = time + (-50) = -50
        # timer() = 0, so 0 < -50 is False
        self.assertFalse(1 in cache)