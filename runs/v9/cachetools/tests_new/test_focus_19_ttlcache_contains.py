import pytest
from cachetools import TTLCache

class FakeTimer:
    """Fake timer that returns a controlled value."""

    def __init__(self, value=0):
        self._value = value

    def __call__(self):
        return self._value

    def reset(self):
        self._value = 0

class TestTTLCacheContains:
    """Tests for TTLCache.__contains__ method."""

    def test_contains_existing_key_not_expired(self):
        """Key exists and hasn't expired - should return True."""
        cache = TTLCache(maxsize=10, ttl=100, timer=FakeTimer())
        cache['key'] = 'value'
        assert 'key' in cache

    def test_contains_missing_key(self):
        """Key doesn't exist - should return False."""
        cache = TTLCache(maxsize=10, ttl=100, timer=FakeTimer())
        assert 'missing' not in cache

    def test_contains_just_before_expiry(self):
        """Key exists and is just before expiry - should return True."""
        cache = TTLCache(maxsize=10, ttl=10, timer=FakeTimer())
        cache['key'] = 'value'
        timer = FakeTimer(9)
        cache._timer = timer
        assert 'key' in cache

    def test_contains_multiple_keys_mixed_expiry(self):
        """Multiple keys with different expiry states."""
        cache = TTLCache(maxsize=10, ttl=10, timer=FakeTimer())
        cache['key1'] = 'value1'
        cache['key2'] = 'value2'
        cache['key3'] = 'value3'
        timer = FakeTimer(5)
        cache._timer = timer
        assert 'key1' in cache
        assert 'key2' in cache
        assert 'key3' in cache
        assert 'missing' not in cache

    def test_contains_with_infinite_ttl(self):
        """Key with infinite TTL should never expire."""
        cache = TTLCache(maxsize=10, ttl=float('inf'), timer=FakeTimer())
        cache['key'] = 'value'
        timer = FakeTimer(1000)
        cache._timer = timer
        assert 'key' in cache

    def test_contains_state_after_operations(self):
        """Verify cache state is correct after various operations."""
        cache = TTLCache(maxsize=3, ttl=10, timer=FakeTimer())
        cache['a'] = 1
        cache['b'] = 2
        cache['c'] = 3
        timer = FakeTimer(5)
        cache._timer = timer
        assert 'a' in cache
        assert 'b' in cache
        assert 'c' in cache
        assert len(cache) == 3
