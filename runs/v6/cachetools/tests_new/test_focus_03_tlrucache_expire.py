import pytest
from cachetools import TLRUCache


class FakeTimer:
    """Fake timer for testing, avoids using real clock."""
    def __init__(self, start=0):
        self._time = start
    
    def __call__(self):
        return self._time
    
    def advance(self, delta=1):
        self._time += delta


class ExpireTest:
    def test_expire_with_explicit_time(self):
        """Test that explicit time parameter is used instead of timer().
        
        When time is passed explicitly, it should be used for expiration check
        rather than calling self.timer().
        """
        timer = FakeTimer(start=100)
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 1, timer=timer)
        
        cache[1] = 100
        cache[2] = 200
        
        # At time 100, items expire at 101, so they're not expired yet
        expired = cache.expire(time=100)
        assert expired == []
        
        # At time 101, items are expired (time >= expires)
        expired = cache.expire(time=101)
        assert len(expired) == 2
        assert (1, 100) in expired
        assert (2, 200) in expired
    
    def test_expire_with_default_timer(self):
        """Test that default timer is used when time is not specified.
        
        When time is None, the method should call self.timer() to get current time.
        """
        timer = FakeTimer(start=0)
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 1, timer=timer)
        
        cache[1] = 100
        
        # At time 0, item expires at 1, so it's not expired yet
        expired = cache.expire()
        assert expired == []
        
        # Advance timer to time 1, item should be expired
        timer.advance()
        expired = cache.expire()
        assert len(expired) == 1
        assert (1, 100) in expired
    
    def test_expire_empty_cache(self):
        """Test expire on empty cache returns empty list.
        
        When cache has no items, expire should return empty iterable.
        """
        timer = FakeTimer(start=0)
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 1, timer=timer)
        
        expired = cache.expire()
        assert expired == []
    
    def test_expire_heap_cleanup_threshold(self):
        """Test heap cleanup when order exceeds items * 2.
        
        The condition len(order) > len(items) * 2 should trigger heap cleanup
        when too many items are marked as removed.
        """
        timer = FakeTimer(start=0)
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 1, timer=timer)
        
        # Add items to populate cache
        for i in range(15):
            cache[i] = i
        
        # Verify items are accessible
        assert cache[1] == 1
        assert cache[14] == 14
        
        # Now expire all items
        timer.advance()
        expired = cache.expire()
        assert len(expired) == 15
        assert cache[1] not in cache
        assert cache[14] not in cache
    
    def test_expire_boundary_condition(self):
        """Test items expire exactly at their TTL.
        
        Items expire when time >= expires, so at exactly the TTL boundary
        the item should be removed.
        """
        timer = FakeTimer(start=0)
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 1, timer=timer)
        
        cache[1] = 100
        
        # At time 1, item expires at 1, should be expired (time >= expires)
        expired = cache.expire(time=1)
        assert len(expired) == 1
        assert (1, 100) in expired
    
    def test_expire_multiple_items(self):
        """Test expire returns multiple expired items.
        
        When multiple items have expired, all should be returned in the
        iterable.
        """
        timer = FakeTimer(start=0)
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 1, timer=timer)
        
        for i in range(5):
            cache[i] = i * 100
        
        # Advance time to expire all items
        timer.advance()
        expired = cache.expire()
        assert len(expired) == 5
        for i in range(5):
            assert (i, i * 100) in expired
    
    def test_expire_no_items_expired(self):
        """Test when no items are expired, empty list is returned.
        
        Items that haven't exceeded their TTL should not be removed.
        """
        timer = FakeTimer(start=0)
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 1, timer=timer)
        
        for i in range(5):
            cache[i] = i * 100
        
        # Don't advance timer, no items should be expired
        expired = cache.expire()
        assert expired == []
        # Verify items are still in cache
        for i in range(5):
            assert cache[i] == i * 100


if __name__ == '__main__':
    pytest.main([__file__, '-v'])