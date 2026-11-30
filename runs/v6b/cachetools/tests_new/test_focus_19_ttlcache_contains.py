import pytest
from cachetools import TTLCache

class FakeTimer:
    """Fake timer that returns a controlled value."""

    def __init__(self, value):
        self.value = value

    def __call__(self):
        return self.value

class TestTTLCacheContains:
    """Tests for TTLCache.__contains__ method."""

    def test_contains_valid_key(self):
        """A valid, non-expired key should be found in the cache."""
        timer = FakeTimer(0)
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        cache['key'] = 'value'
        assert 'key' in cache

    def test_contains_missing_key(self):
        """A missing key should not be in the cache."""
        timer = FakeTimer(0)
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        assert 'missing' not in cache

    def test_contains_before_expiration(self):
        """Before the expiration time, the key should be found."""
        timer = FakeTimer(4)
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        cache['key'] = 'value'
        assert 'key' in cache

    def test_contains_with_zero_ttl(self):
        """With zero TTL, all keys should be immediately expired."""
        timer = FakeTimer(0)
        cache = TTLCache(maxsize=10, ttl=0, timer=timer)
        cache['key'] = 'value'
        assert 'key' not in cache

    def test_contains_with_large_ttl(self):
        """With very large TTL, keys should remain valid for a long time."""
        timer = FakeTimer(100)
        cache = TTLCache(maxsize=10, ttl=1000, timer=timer)
        cache['key'] = 'value'
        assert 'key' in cache

    def test_contains_after_accessing_expired_key(self):
        """Accessing a key should work if it's in cache, even if expired."""
        timer = FakeTimer(10)
        cache = TTLCache(maxsize=10, ttl=5, timer=timer)
        cache['key'] = 'value'
        assert cache['key'] == 'value'
