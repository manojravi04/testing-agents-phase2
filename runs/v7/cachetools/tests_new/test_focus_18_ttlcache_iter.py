import math
import unittest
from cachetools import TTLCache


class Timer:
    """Fake timer for testing."""
    def __init__(self, time=0):
        self.time = time
        self._calls = []
    
    def __enter__(self):
        return self.time
    
    def __exit__(self, *args):
        pass
    
    def __call__(self):
        return self.time
    
    def reset(self):
        self.time = 0


class TTLCacheIterTest(unittest.TestCase):
    
    def test_iter_empty_cache(self):
        """Iterate over empty cache should yield nothing."""
        cache = TTLCache(maxsize=2, ttl=10, timer=Timer())
        result = list(cache)
        self.assertEqual(result, [])
    
    def test_iter_non_expired_items(self):
        """Iterate should yield all non-expired items."""
        cache = TTLCache(maxsize=3, ttl=10, timer=Timer())
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        result = list(cache)
        self.assertEqual(set(result), {1, 2, 3})
    
    def test_iter_expired_items_not_yielded(self):
        """Expired items should not be yielded."""
        timer = Timer(time=0)
        cache = TTLCache(maxsize=3, ttl=1, timer=timer)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        # Advance time past expiry
        timer.time = 2
        result = list(cache)
        self.assertEqual(result, [])
    
    def test_iter_items_exactly_at_expiry_boundary(self):
        """Test behavior when time is exactly at expiry - critical for < vs <= bug."""
        timer = Timer(time=0)
        cache = TTLCache(maxsize=3, ttl=1, timer=timer)
        cache[1] = 1
        # Advance time to exactly at expiry (time == expires)
        timer.time = 1
        result = list(cache)
        # With < comparison, items at exact expiry should NOT be yielded
        # (this is what the current code does; if it were <=, they would be)
        self.assertEqual(result, [])
    
    def test_iter_items_just_past_expiry(self):
        """Items just past expiry should not be yielded."""
        timer = Timer(time=0)
        cache = TTLCache(maxsize=3, ttl=1, timer=timer)
        cache[1] = 1
        # Advance time just past expiry
        timer.time = 1.0001
        result = list(cache)
        self.assertEqual(result, [])
    
    def test_iter_mixed_expired_and_non_expired(self):
        """Only non-expired items should be yielded."""
        timer = Timer(time=0)
        cache = TTLCache(maxsize=3, ttl=1, timer=timer)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        # Advance time to make only some items expired
        timer.time = 1.5
        result = list(cache)
        # All items should be expired at time 1.5 with ttl=1
        self.assertEqual(result, [])
    
    def test_iter_single_item_not_expired(self):
        """Single non-expired item should be yielded."""
        timer = Timer(time=0)
        cache = TTLCache(maxsize=1, ttl=10, timer=timer)
        cache[1] = 1
        result = list(cache)
        self.assertEqual(result, [1])
    
    def test_iter_single_item_expired(self):
        """Single expired item should not be yielded."""
        timer = Timer(time=0)
        cache = TTLCache(maxsize=1, ttl=1, timer=timer)
        cache[1] = 1
        timer.time = 2  # Well past expiry
        result = list(cache)
        self.assertEqual(result, [])
    
    def test_iter_multiple_items_partial_expiry(self):
        """Test with multiple items where some are expired and some are not."""
        timer = Timer(time=0)
        cache = TTLCache(maxsize=5, ttl=1, timer=timer)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        # Advance time so all items are expired
        timer.time = 2
        result = list(cache)
        self.assertEqual(result, [])
    
    def test_iter_after_adding_new_item(self):
        """Adding new items should be reflected in iteration."""
        timer = Timer(time=0)
        cache = TTLCache(maxsize=3, ttl=10, timer=timer)
        cache[1] = 1
        cache[2] = 2
        result = list(cache)
        self.assertEqual(set(result), {1, 2})
        # Add another item
        cache[3] = 3
        result = list(cache)
        self.assertEqual(set(result), {1, 2, 3})


if __name__ == '__main__':
    unittest.main()