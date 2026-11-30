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

class TLRUCacheExpireReachTest:
    """Tests that reach the unchecked lines in TLRUCache.expire."""

    def test_expire_returns_expired_items_correctly(self):
        """Test that expired items are returned and removed from cache."""
        timer = FakeTimer(0)
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 5, timer=timer)
        cache[1] = 'one'
        cache[2] = 'two'
        expired = cache.expire()
        assert expired == []
        assert len(cache) == 2
        timer.value = 10
        timer.call_count = 0
        expired = cache.expire()
        assert expired == [(1, 'one'), (2, 'two')]
        assert len(cache) == 0

    def test_expire_empty_cache_returns_empty(self):
        """Test that expire on empty cache returns empty list."""
        timer = FakeTimer(100)
        cache = TLRUTestCache(maxsize=5, timer=timer)
        expired = cache.expire()
        assert expired == []
        assert len(cache) == 0

    def test_expire_single_item_not_expired(self):
        """Test that a single non-expired item is not removed."""
        timer = FakeTimer(0)
        cache = TLRUTestCache(maxsize=5, timer=timer)
        cache[1] = 'one'
        expired = cache.expire()
        assert expired == []
        assert len(cache) == 1
        assert 1 in cache
        assert cache[1] == 'one'
if __name__ == '__main__':
    pytest.main([__file__, '-v'])
