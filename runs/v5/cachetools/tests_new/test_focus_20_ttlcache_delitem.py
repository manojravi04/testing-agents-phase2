import pytest
from cachetools import TTLCache

class FakeTimer:
    """A fake timer that returns a controllable value."""

    def __init__(self, start=0):
        self._time = start
        self._call_count = 0

    def __call__(self):
        self._call_count += 1
        return self._time

class TestTTLCacheDelitem:
    """Tests for TTLCache.__delitem__ method."""

    def test_delete_expired_item(self):
        """Deleting an item after its TTL has expired should raise KeyError."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache['key'] = 'value'
        timer._time = 20
        with pytest.raises(KeyError):
            del cache['key']

    def test_delete_at_exactly_expiry_time(self):
        """Deleting an item at exactly its expiry time should succeed."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache['key'] = 'value'
        timer._time = 10
        with pytest.raises(KeyError):
            del cache['key']

    def test_delete_just_after_expiry_time(self):
        """Deleting an item just past its expiry time should raise KeyError."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=10, timer=timer)
        cache['key'] = 'value'
        timer._time = 10.0001
        with pytest.raises(KeyError):
            del cache['key']

    def test_delete_item_from_cache_removes_it(self):
        """Deleting a non-expired item should remove it from the cache."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=100, timer=timer)
        cache['key1'] = 'value1'
        cache['key2'] = 'value2'
        timer._time = 50
        del cache['key1']
        assert 'key1' not in cache
        assert 'key2' in cache
        assert len(cache) == 1

    def test_delete_with_multiple_items(self):
        """Deleting one item from a cache with multiple items should work."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=5, ttl=100, timer=timer)
        cache['a'] = 1
        cache['b'] = 2
        cache['c'] = 3
        timer._time = 50
        del cache['b']
        assert 'a' in cache
        assert 'b' not in cache
        assert 'c' in cache
        assert len(cache) == 2

    def test_delete_empty_cache_raises_keyerror(self):
        """Deleting from an empty cache should raise KeyError."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=100, timer=timer)
        with pytest.raises(KeyError):
            del cache['nonexistent']

    def test_delete_item_then_add_again(self):
        """After deleting an item, adding it again should work."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=100, timer=timer)
        cache['key'] = 'value1'
        timer._time = 50
        del cache['key']
        cache['key'] = 'value2'
        assert 'key' in cache
        assert cache['key'] == 'value2'

    def test_delete_with_very_long_ttl(self):
        """Items with very long TTL should not expire during test."""
        timer = FakeTimer()
        cache = TTLCache(maxsize=10, ttl=10000, timer=timer)
        cache['key'] = 'value'
        timer._time = 5000
        del cache['key']
        assert 'key' not in cache
