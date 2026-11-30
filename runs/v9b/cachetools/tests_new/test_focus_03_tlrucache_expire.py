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

    def test_expire_returns_expired_items(self):
        """Test that expired items are returned and removed."""
        timer = FakeTimer(0)
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 5, timer=timer)
        cache[1] = 'one'
        cache[2] = 'two'
        expired = cache.expire()
        assert expired == []
        assert len(cache) == 2

    def test_expire_removes_at_expiration(self):
        """Test items are removed when time reaches expiration."""
        timer = FakeTimer(0)
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 10, timer=timer)
        cache[1] = 'one'
        cache[2] = 'two'
        timer.value = 10
        expired = cache.expire()
        assert len(expired) == 2
        assert expired == [(1, 'one'), (2, 'two')]
        assert len(cache) == 0

    def test_expire_preserves_non_expired(self):
        """Test non-expired items remain in cache."""
        timer = FakeTimer(0)
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100, timer=timer)
        cache[1] = 'one'
        cache[2] = 'two'
        timer.value = 50
        expired = cache.expire()
        assert expired == []
        assert len(cache) == 2

    def test_expire_with_finite_ttu(self):
        """Test expire with finite time-to-use."""
        timer = FakeTimer(0)
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 10, timer=timer)
        cache[1] = 'one'
        cache[2] = 'two'
        cache[3] = 'three'
        timer.value = 10
        expired = cache.expire()
        assert len(expired) == 3
        assert len(cache) == 0

    def test_expire_empty_cache(self):
        """Test expire on empty cache."""
        timer = FakeTimer(0)
        cache = TLRUTestCache(maxsize=5, timer=timer)
        expired = cache.expire()
        assert expired == []
        assert len(cache) == 0

    def test_expire_with_one_item(self):
        """Test expire with single item."""
        timer = FakeTimer(0)
        cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: t + 5, timer=timer)
        cache[1] = 'one'
        expired = cache.expire()
        assert expired == []
        assert len(cache) == 1
        timer.value = 10
        expired = cache.expire()
        assert expired == [(1, 'one')]
        assert len(cache) == 0

    def test_expire_boundary_condition(self):
        """Test expire at exact boundary - items not expired when time equals expires."""
        timer = FakeTimer(0)
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 10, timer=timer)
        cache[1] = 'one'
        timer.value = 9
        expired = cache.expire()
        assert expired == []
        assert len(cache) == 1

    def test_expire_multiple_calls(self):
        """Test multiple expire calls work correctly."""
        timer = FakeTimer(0)
        cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 5, timer=timer)
        cache[1] = 'one'
        cache[2] = 'two'
        expired1 = cache.expire()
        assert expired1 == []
        assert len(cache) == 2
        timer.value = 5
        expired2 = cache.expire()
        assert expired2 == [(1, 'one'), (2, 'two')]
        assert len(cache) == 0

    def test_expire_order_cleanup_threshold(self):
        """Test order cleanup when len(order) > len(items) * 2."""
        timer = FakeTimer(0)
        cache = TLRUTestCache(maxsize=10, timer=timer)
        for i in range(5):
            cache[i] = f'value_{i}'
        expired = cache.expire()
        for i in range(5, 10):
            cache[i] = f'value_{i}'
        expired = cache.expire()
        assert len(expired) == 0
        assert len(cache) == 10
