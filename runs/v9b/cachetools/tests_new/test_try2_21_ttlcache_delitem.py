import pytest
from cachetools import TTLCache

class FakeTimer:
    """Fake timer that returns a fixed value."""

    def __init__(self, value):
        self.value = value

    def __call__(self):
        return self.value

class TestTTLCacheDelitem:
    """Tests for TTLCache.__delitem__ focusing on edge cases and documented behavior."""

    def test_delitem_empty_cache_raises_keyerror(self):
        """Deleting from an empty cache should raise KeyError."""
        timer = FakeTimer(0)
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        with pytest.raises(KeyError):
            del cache['nonexistent']

    def test_delitem_with_maxsize_one(self):
        """Deleting the only item in a maxsize=1 cache."""
        timer = FakeTimer(10)
        cache = TTLCache(maxsize=1, ttl=5, timer=timer)
        cache['only'] = 'value'
        del cache['only']
        assert 'only' not in cache
        assert len(cache) == 0

    def test_delitem_sequence_multiple_valid_items(self):
        """Deleting multiple valid items in sequence."""
        timer = FakeTimer(10)
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        cache['a'] = 1
        cache['b'] = 2
        cache['c'] = 3
        del cache['b']
        assert len(cache) == 2
        assert 'a' in cache
        assert 'c' in cache
        del cache['a']
        assert len(cache) == 1
        assert 'c' in cache

    def test_delitem_many_items_then_delete_first(self):
        """Deleting first added item after many items in cache."""
        timer = FakeTimer(10)
        cache = TTLCache(maxsize=5, ttl=5, timer=timer)
        cache['first'] = 1
        cache['second'] = 2
        cache['third'] = 3
        cache['fourth'] = 4
        cache['fifth'] = 5
        del cache['first']
        assert 'first' not in cache
        assert len(cache) == 4
        assert 'second' in cache
        assert 'third' in cache
        assert 'fourth' in cache
        assert 'fifth' in cache

    def test_delitem_with_zero_ttl(self):
        """Deleting item when TTL is zero (immediately expired)."""
        timer = FakeTimer(0)
        cache = TTLCache(maxsize=10, ttl=0, timer=timer)
        cache['key'] = 'value'
        del cache['key']
        assert 'key' not in cache
        assert len(cache) == 0

    def test_delitem_with_negative_ttl(self):
        """Deleting item when TTL is negative (already expired)."""
        timer = FakeTimer(0)
        cache = TTLCache(maxsize=10, ttl=-5, timer=timer)
        cache['key'] = 'value'
        with pytest.raises(KeyError):
            del cache['key']
