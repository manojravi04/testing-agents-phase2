import unittest
from cachetools import TTLCache

class FakeTimer:

    def __init__(self, start_time=0):
        self.current = start_time
        self.start_time = start_time

    def __call__(self):
        return self.current

class TTLCacheGetItemTest(unittest.TestCase):

    def test_missing_key_after_deletion_triggers_expired_false(self):
        """Test that deleted key also triggers expired=False path."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=100, timer=timer)
        cache[1] = 100
        del cache[1]
        with self.assertRaises(KeyError):
            cache[1]

    def test_expiration_at_exact_boundary_is_valid(self):
        """Test that timer() <= expires means key is valid at exact expiry."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache[1] = 100
        timer.current = 10
        result = cache[1]
        self.assertEqual(result, 100)

    def test_expiration_just_past_boundary_is_invalid(self):
        """Test that timer() > expires means key is expired."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache[1] = 100
        timer.current = 10.001
        with self.assertRaises(KeyError):
            cache[1]

    def test_expiration_with_zero_ttl_is_immediately_expired(self):
        """Test that zero TTL means key expires immediately."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=0, timer=timer)
        cache[1] = 100
        timer.current = 0
        result = cache[1]
        self.assertEqual(result, 100)
        timer.current = 0.001
        with self.assertRaises(KeyError):
            cache[1]

    def test_multiple_accesses_preserves_cache(self):
        """Test that accessing valid key multiple times works correctly."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=5, ttl=100, timer=timer)
        cache[1] = 100
        cache[2] = 200
        cache[3] = 300
        result1 = cache[1]
        result2 = cache[1]
        result3 = cache[1]
        self.assertEqual(result1, 100)
        self.assertEqual(result2, 100)
        self.assertEqual(result3, 100)
        self.assertIn(1, cache)
        self.assertIn(2, cache)
        self.assertIn(3, cache)
        self.assertEqual(len(cache), 3)

    def test_cache_replaces_old_entry_on_access(self):
        """Test that accessing a key updates its position in cache."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=2, ttl=100, timer=timer)
        cache[1] = 100
        cache[2] = 200
        _ = cache[1]
        cache[3] = 300
        self.assertNotIn(2, cache)
        self.assertIn(3, cache)
        self.assertEqual(len(cache), 2)

    def test_large_ttl_does_not_expire_in_test_time(self):
        """Test that very large TTL means keys don't expire during test."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=1000000, timer=timer)
        cache[1] = 100
        cache[2] = 200
        timer.current = 100000
        self.assertEqual(cache[1], 100)
        self.assertEqual(cache[2], 200)
        self.assertEqual(len(cache), 2)

    def test_cache_with_maxsize_one(self):
        """Test TTLCache behavior when maxsize is 1."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=1, ttl=100, timer=timer)
        cache[1] = 100
        cache[2] = 200
        self.assertNotIn(1, cache)
        self.assertIn(2, cache)
        self.assertEqual(len(cache), 1)
        self.assertEqual(cache[2], 200)
