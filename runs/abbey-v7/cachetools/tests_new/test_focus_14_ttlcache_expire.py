import pytest
from cachetools import TTLCache


class FakeTimer:
    """Fake timer to control time in tests."""
    def __init__(self, start=0):
        self._time = start
    
    def __call__(self):
        return self._time
    
    def advance(self, delta=1):
        self._time += delta


def test_expire_without_time_uses_timer():
    """Test expire() without explicit time uses self.timer()."""
    timer = FakeTimer()
    cache = TTLCache(maxsize=5, ttl=1, timer=timer)
    
    cache[1] = 'a'
    cache[2] = 'b'
    
    # Advance time past TTL
    timer.advance(2)
    
    # Call expire without time argument - should use timer
    expired = cache.expire()
    
    # Both items should be expired
    assert len(expired) == 2
    assert (1, 'a') in expired
    assert (2, 'b') in expired


def test_expire_with_explicit_time():
    """Test expire() with explicit time argument."""
    timer = FakeTimer()
    cache = TTLCache(maxsize=5, ttl=1, timer=timer)
    
    cache[1] = 'a'
    cache[2] = 'b'
    
    # Use explicit time that's past TTL
    expired = cache.expire(time=100)
    
    # Both items should be expired
    assert len(expired) == 2
    assert (1, 'a') in expired
    assert (2, 'b') in expired


def test_expire_empty_cache():
    """Test expire() on empty cache returns empty list."""
    timer = FakeTimer()
    cache = TTLCache(maxsize=5, ttl=1, timer=timer)
    
    expired = cache.expire()
    
    # No items to expire
    assert expired == []
    assert len(cache) == 0


def test_expire_no_items_expired():
    """Test expire() when no items have exceeded TTL."""
    timer = FakeTimer()
    cache = TTLCache(maxsize=5, ttl=1, timer=timer)
    
    cache[1] = 'a'
    cache[2] = 'b'
    
    # Time is still at start, within TTL
    expired = cache.expire()
    
    # No items should be expired
    assert expired == []
    assert len(cache) == 2
    assert cache[1] == 'a'
    assert cache[2] == 'b'


def test_expire_boundary_within_ttl():
    """Test expire() at time exactly at TTL - should not expire."""
    timer = FakeTimer()
    cache = TTLCache(maxsize=5, ttl=1, timer=timer)
    
    cache[1] = 'a'
    
    # Time exactly at TTL (time < expires is False, so not expired)
    expired = cache.expire(time=1)
    
    # Item should still be in cache
    assert expired == []
    assert len(cache) == 1
    assert cache[1] == 'a'


def test_expire_boundary_past_ttl():
    """Test expire() just past TTL - should expire."""
    timer = FakeTimer()
    cache = TTLCache(maxsize=5, ttl=1, timer=timer)
    
    cache[1] = 'a'
    
    # Time just past TTL (time < expires is False, so expired)
    expired = cache.expire(time=1.0001)
    
    # Item should be expired and removed
    assert expired == [(1, 'a')]
    assert len(cache) == 0


def test_expire_mixed_expired_items():
    """Test expire() with some items expired, some not."""
    timer = FakeTimer()
    cache = TTLCache(maxsize=5, ttl=1, timer=timer)
    
    cache[1] = 'a'
    cache[2] = 'b'
    cache[3] = 'c'
    
    # Advance time by 0.5 seconds
    timer.advance(0.5)
    
    # Add item 4
    cache[4] = 'd'
    
    # Advance time by another 0.5 seconds (total 1.0)
    timer.advance(0.5)
    
    # Items 1, 2, 3 should be expired, item 4 should be valid
    expired = cache.expire(time=1)
    
    # Three items should be expired
    assert len(expired) == 3
    assert (1, 'a') in expired
    assert (2, 'b') in expired
    assert (3, 'c') in expired
    
    # Item 4 should remain
    assert len(cache) == 1
    assert cache[4] == 'd'


def test_expire_all_items_expired():
    """Test expire() when all items are expired."""
    timer = FakeTimer()
    cache = TTLCache(maxsize=5, ttl=1, timer=timer)
    
    cache[1] = 'a'
    cache[2] = 'b'
    cache[3] = 'c'
    
    # Advance time past all TTLs
    timer.advance(10)
    
    # All items should be expired
    expired = cache.expire()
    
    assert len(expired) == 3
    assert (1, 'a') in expired
    assert (2, 'b') in expired
    assert (3, 'c') in expired
    
    # Cache should be empty
    assert len(cache) == 0