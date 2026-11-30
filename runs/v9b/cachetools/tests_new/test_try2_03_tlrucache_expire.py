import math
import pytest
from cachetools import TLRUCache


class FakeTimer:
    """Fake timer that returns a fixed value."""
    def __init__(self, value=0):
        self.value = value
        self.call_count = 0

    def __call__(self):
        self.call_count += 1
        return self.value


class TLRUTestCache(TLRUCache):
    """TLRUCache with infinite TTL by default for testing."""
    def default_ttu(self, _key, _value, _time):
        return math.inf

    def __init__(self, maxsize, ttu=None, **kwargs):
        if ttu is None:
            ttu = self.default_ttu
        super().__init__(maxsize, ttu, **kwargs)


class TLRUCacheExpireTest:
    """Tests for TLRUCache.expire method."""

    def test_expire_empty_cache(self):
        """Test expire on an empty cache returns empty list."""
        timer = FakeTimer(0)
        cache = TLRUTestCache(maxsize=5, timer=timer)
        expired = cache.expire()
        assert expired == []
        assert len(cache) == 0

    def test_expire_no_timer_call_when_time_provided(self):
        """Test that timer is not called when explicit time is provided."""
        timer = FakeTimer(0)
        cache = TLRUTestCache(maxsize=5, timer=timer)
        cache[1] = "one"
        # When time is explicitly provided, timer should not be called
        expired = cache.expire(time=100)
        assert timer.call_count == 0
        assert expired == []

    def test_expire_removes_all_expired_items(self):
        """Test that all expired items are removed from cache."""
        timer = FakeTimer(0)
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 1, timer=timer)
        cache[1] = "one"
        cache[2] = "two"
        cache[3] = "three"
        # At time 0, items expire at time 1, so they are already expired
        expired = cache.expire()
        assert len(expired) == 3
        assert len(cache) == 0

    def test_expire_preserves_non_expired_items(self):
        """Test that non-expired items remain in cache."""
        timer = FakeTimer(0)
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100, timer=timer)
        cache[1] = "one"
        cache[2] = "two"
        # At time 0, items expire at time 100, so not expired yet
        expired = cache.expire()
        assert expired == []
        assert len(cache) == 2
        assert cache[1] == "one"
        assert cache[2] == "two"

    def test_expire_multiple_consecutive_calls(self):
        """Test multiple consecutive expire calls."""
        timer = FakeTimer(0)
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 5, timer=timer)
        cache[1] = "one"
        cache[2] = "two"
        # First call at time 0 - nothing expired
        expired1 = cache.expire()
        assert expired1 == []
        # Advance timer to time 6 - items now expired
        timer.value = 6
        expired2 = cache.expire()
        assert len(expired2) == 2
        # Second call - cache is empty
        expired3 = cache.expire()
        assert expired3 == []

    def test_expire_with_cache_at_maxsize(self):
        """Test expire when cache is at maxsize."""
        timer = FakeTimer(0)
        cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 1, timer=timer)
        cache[1] = "one"
        cache[2] = "two"
        cache[3] = "three"
        # At time 0, all items expire at time 1
        expired = cache.expire()
        assert len(expired) == 3
        assert len(cache) == 0

    def test_expire_with_time_just_at_boundary(self):
        """Test expire when time is exactly at expiration boundary."""
        timer = FakeTimer(0)
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 10, timer=timer)
        cache[1] = "one"
        # At time 0, item expires at time 10
        # Time is less than expires (0 < 10), so not expired
        expired = cache.expire(time=0)
        assert expired == []
        assert len(cache) == 1

    def test_expire_with_time_just_past_boundary(self):
        """Test expire when time is just past expiration boundary."""
        timer = FakeTimer(0)
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 10, timer=timer)
        cache[1] = "one"
        # At time 11, item expires at time 10, so 11 >= 10 means expired
        expired = cache.expire(time=11)
        assert len(expired) == 1
        assert len(cache) == 0

    def test_expire_interaction_with_lru_eviction(self):
        """Test expire when cache needs LRU eviction due to size."""
        timer = FakeTimer(0)
        cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=timer)
        cache[1] = "one"
        cache[2] = "two"
        # Add a third item - should evict LRU item (1)
        cache[3] = "three"
        assert len(cache) == 2
        # Nothing should expire yet
        expired = cache.expire()
        assert expired == []
        assert len(cache) == 2

    def test_expire_with_large_order_cleanup_needed(self):
        """Test order cleanup when order list is much larger than items."""
        timer = FakeTimer(0)
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100, timer=timer)
        # Add items to cache
        for i in range(10):
            cache[i] = f"value_{i}"
        # Add more items
        for i in range(10, 20):
            cache[i] = f"value_{i}"
        # Now cache is at maxsize, LRU eviction should have occurred
        # Expire should work normally
        expired = cache.expire()
        assert len(expired) == 0
        assert len(cache) == 10