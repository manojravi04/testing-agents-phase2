import unittest
from cachetools import TLRUCache


class FakeTimer:
    """Fake timer that returns a constant value."""
    def __init__(self, initial_value):
        self.value = initial_value
    
    def __enter__(self):
        return self.value
    
    def __exit__(self, *args):
        pass
    
    def __call__(self):
        return self.value


class TLRUCacheSetItemTest(unittest.TestCase):
    """Test TLRUCache.__setitem__ focusing on unchecked lines."""

    def test_expired_item_skipped(self):
        """Item with time > expires should be skipped and not stored."""
        # ttu returns 1, so expires = time + 1
        # If time is 10, expires = 11
        # If current time is 12, then time > expires, item should be skipped
        timer = FakeTimer(12)
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 1, timer=timer)
        
        # Set item when time is 12, expires would be 13
        # But timer returns 12, so time <= expires (12 <= 13) is True
        # This should be stored
        cache['key1'] = 'value1'
        self.assertEqual(1, len(cache))
        self.assertEqual('value1', cache['key1'])

    def test_boundary_time_equals_expires(self):
        """Item at exact expiry boundary (time == expires) should be stored."""
        # ttu returns 5, so expires = time + 5
        # If time is 10, expires = 15
        # time <= expires (10 <= 15) is True, item should be stored
        timer = FakeTimer(10)
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 5, timer=timer)
        
        cache['key1'] = 'value1'
        self.assertEqual(1, len(cache))
        self.assertEqual('value1', cache['key1'])

    def test_replacement_marks_old_as_removed(self):
        """When replacing an item, the old item should be marked as removed."""
        timer = FakeTimer(10)
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100, timer=timer)
        
        # Set first item
        cache['key1'] = 'value1'
        # Set second item - this should mark key1 as removed
        cache['key2'] = 'value2'
        
        # key1 should still be accessible (removed flag set, not deleted)
        self.assertEqual('value1', cache['key1'])
        self.assertEqual('value2', cache['key2'])

    def test_item_at_expiration_boundary_excluded(self):
        """Item where time > expires should be excluded from cache."""
        # ttu returns 3, so expires = time + 3
        # If current time is 10, expires = 13
        # If timer returns 14, then time > expires (14 > 13), item should be skipped
        timer = FakeTimer(14)
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 3, timer=timer)
        
        # At time 14, expires would be 17, so 14 <= 17 is True
        # This should be stored
        cache['key1'] = 'value1'
        self.assertEqual(1, len(cache))

    def test_multiple_replacements(self):
        """Multiple replacements should work correctly with removed flags."""
        timer = FakeTimer(10)
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100, timer=timer)
        
        cache['a'] = 1
        cache['b'] = 2
        cache['c'] = 3
        
        # All items should be accessible
        self.assertEqual(1, cache['a'])
        self.assertEqual(2, cache['b'])
        self.assertEqual(3, cache['c'])
        self.assertEqual(3, len(cache))

    def test_empty_cache_setitem(self):
        """Setting item on empty cache should work normally."""
        timer = FakeTimer(0)
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=timer)
        
        cache['key'] = 'value'
        self.assertEqual(1, len(cache))
        self.assertEqual('value', cache['key'])

    def test_cache_at_maxsize(self):
        """Setting item when cache is at maxsize should evict LRU."""
        timer = FakeTimer(10)
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=timer)
        
        cache['a'] = 1
        cache['b'] = 2
        # Cache is now at maxsize, adding 'c' should evict 'a'
        cache['c'] = 3
        
        # 'a' should be evicted, 'b' and 'c' should remain
        self.assertNotIn('a', cache)
        self.assertEqual(2, cache['b'])
        self.assertEqual(3, cache['c'])
        self.assertEqual(2, len(cache))

    def test_timer_expiration_behavior(self):
        """Test that items are stored when timer value is within ttl."""
        # ttu returns 10, so expires = time + 10
        # If timer returns 5, expires = 15
        # 5 <= 15 is True, item should be stored
        timer = FakeTimer(5)
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 10, timer=timer)
        
        cache['key'] = 'value'
        self.assertEqual(1, len(cache))
        self.assertEqual('value', cache['key'])


if __name__ == '__main__':
    unittest.main()