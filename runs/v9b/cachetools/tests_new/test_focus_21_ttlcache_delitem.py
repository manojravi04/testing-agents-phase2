import pytest
from cachetools import TTLCache

class FakeTimer:
    """Fake timer that returns a fixed value."""

    def __init__(self, value):
        self.value = value

    def __call__(self):
        return self.value

class TestTTLCacheDelitem:
    """Tests for TTLCache.__delitem__ focusing on expiration boundary conditions."""

    def test_delitem_valid_item(self):
        """Deleting a valid (non-expired) item should succeed."""
        timer = FakeTimer(10)
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        cache['key'] = 'value'
        del cache['key']
        assert 'key' not in cache
        assert len(cache) == 0

    def test_delitem_at_exact_expiration_boundary(self):
        """Deleting an item at exactly the expiration time should succeed.
        
        At timer() == expires, the condition (timer() <= expires) is True,
        so the item is still valid and deletion should work.
        """
        timer = FakeTimer(10)
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache['key'] = 'value'
        del cache['key']
        assert 'key' not in cache
        assert len(cache) == 0

    def test_delitem_just_before_expiration(self):
        """Deleting an item just before expiration should succeed."""
        timer = FakeTimer(9)
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache['key'] = 'value'
        del cache['key']
        assert 'key' not in cache
        assert len(cache) == 0

    def test_delitem_with_zero_ttl(self):
        """Items with zero TTL are immediately expired."""
        timer = FakeTimer(100)
        cache = TTLCache(maxsize=10, ttl=0, timer=timer)
        cache['key'] = 'value'
        del cache['key']
        assert 'key' not in cache

    def test_delitem_with_large_ttl(self):
        """Items with large TTL should remain valid for a while."""
        timer = FakeTimer(10)
        cache = TTLCache(maxsize=10, ttl=1000, timer=timer)
        cache['key'] = 'value'
        del cache['key']
        assert 'key' not in cache
        assert len(cache) == 0

    def test_delitem_empty_cache(self):
        """Deleting from empty cache raises KeyError."""
        timer = FakeTimer(10)
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        with pytest.raises(KeyError):
            del cache['nonexistent']
