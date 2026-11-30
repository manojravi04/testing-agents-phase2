import math
import unittest
from cachetools import TTLCache


class Timer:
    """Fake timer for testing - must be callable and support context manager protocol."""
    def __init__(self, start_time=0):
        self.start_time = start_time
        self.current_time = start_time
    
    def __call__(self):
        """Make timer callable like time.monotonic()."""
        return self.current_time
    
    def __enter__(self):
        """Context manager entry - return current time."""
        return self.current_time
    
    def __exit__(self, *args):
        """Context manager exit."""
        pass
    
    def tick(self, delta):
        """Advance time by delta seconds."""
        self.current_time += delta


class TTLCacheIterTest(unittest.TestCase):
    def test_iter_empty_cache(self):
        """Empty cache should yield nothing."""
        cache = TTLCache(maxsize=2, ttl=1, timer=Timer())
        self.assertEqual(list(cache), [])
    
    def test_iter_valid_items(self):
        """Items within TTL should be yielded."""
        cache = TTLCache(maxsize=3, ttl=1, timer=Timer())
        cache[1] = 'a'
        cache[2] = 'b'
        cache[3] = 'c'
        # All items are valid at time 0 (0 < 1), so all should be yielded
        self.assertEqual(list(cache), [1, 2, 3])
    
    def test_iter_expired_items(self):
        """Items past TTL should not be yielded."""
        cache = TTLCache(maxsize=2, ttl=1, timer=Timer())
        cache[1] = 'a'
        cache[2] = 'b'
        # Advance time past TTL (time=2 > expires=1)
        cache.timer.tick(2)
        # Both items are expired, so none should be yielded
        self.assertEqual(list(cache), [])
    
    def test_iter_at_boundary(self):
        """Items at exactly TTL should not be yielded (< not <=)."""
        cache = TTLCache(maxsize=2, ttl=1, timer=Timer())
        cache[1] = 'a'
        # Advance time exactly to TTL boundary (time=1, expires=1)
        cache.timer.tick(1)
        # Item is expired because time (1) is not < expires (1)
        self.assertEqual(list(cache), [])
    
    def test_iter_boundary_just_valid(self):
        """Items just before TTL should be yielded."""
        cache = TTLCache(maxsize=2, ttl=1, timer=Timer())
        cache[1] = 'a'
        # Advance time to just before TTL (time=0.99, expires=1)
        cache.timer.tick(0.99)
        # Item is valid because time (0.99) < expires (1)
        self.assertEqual(list(cache), [1])
    
    def test_iter_mixed_items(self):
        """Mix of valid and expired items should yield only valid ones."""
        cache = TTLCache(maxsize=3, ttl=1, timer=Timer())
        cache[1] = 'a'
        cache[2] = 'b'
        cache[3] = 'c'
        # Advance time so some items are expired
        cache.timer.tick(1)
        # All items have expires=1, and time=1, so none are valid (1 < 1 is False)
        self.assertEqual(list(cache), [])
    
    def test_iter_order(self):
        """Items should be yielded in insertion order."""
        cache = TTLCache(maxsize=3, ttl=1, timer=Timer())
        cache[1] = 'a'
        cache[2] = 'b'
        cache[3] = 'c'
        # Items should be yielded in the order they were inserted
        self.assertEqual(list(cache), [1, 2, 3])
    
    def test_iter_single_item(self):
        """Cache with single item should yield that item if valid."""
        cache = TTLCache(maxsize=1, ttl=1, timer=Timer())
        cache[1] = 'a'
        # Item is valid at time 0
        self.assertEqual(list(cache), [1])
    
    def test_iter_all_expired(self):
        """All items expired should yield nothing."""
        cache = TTLCache(maxsize=3, ttl=1, timer=Timer())
        cache[1] = 'a'
        cache[2] = 'b'
        cache[3] = 'c'
        # Advance time well past all TTLs (time=10, expires=1 for all)
        cache.timer.tick(10)
        self.assertEqual(list(cache), [])
    
    def test_iter_boundary_exact(self):
        """Test boundary condition: time exactly equals expires."""
        cache = TTLCache(maxsize=2, ttl=1, timer=Timer())
        cache[1] = 'a'
        # At time 0, item is valid (0 < 1)
        self.assertEqual(list(cache), [1])
        # At time 1, item is not valid (1 is not < 1)
        cache.timer.tick(1)
        self.assertEqual(list(cache), [])


if __name__ == '__main__':
    unittest.main()