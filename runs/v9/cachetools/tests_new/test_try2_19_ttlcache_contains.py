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

class TestTTLCacheContainsNew:
    """New tests for TTLCache.__contains__ method covering edge cases."""

    def test_contains_key_after_deletion(self):
        """Key was deleted from cache - should return False."""
        cache = TTLCache(maxsize=10, ttl=100, timer=FakeTimer())
        cache['key'] = 'value'
        del cache['key']
        assert 'key' not in cache

    def test_contains_with_maxsize_one(self):
        """Cache with maxsize=1, checking for the single key."""
        cache = TTLCache(maxsize=1, ttl=100, timer=FakeTimer())
        cache['only_key'] = 'value'
        assert 'only_key' in cache

    def test_contains_key_never_added(self):
        """Key was never added to cache - should return False."""
        cache = TTLCache(maxsize=10, ttl=100, timer=FakeTimer())
        assert 'never_added' not in cache

    def test_contains_key_at_expiry_minus_one(self):
        """Key exists at TTL-1 - should return True."""
        cache = TTLCache(maxsize=10, ttl=10, timer=FakeTimer())
        cache['key'] = 'value'
        timer = FakeTimer(9)
        cache._timer = timer
        assert 'key' in cache

    def test_contains_multiple_operations_sequence(self):
        """Multiple add/check/delete operations sequence."""
        cache = TTLCache(maxsize=10, ttl=100, timer=FakeTimer())
        cache['a'] = '1'
        cache['b'] = '2'
        cache['c'] = '3'
        assert 'a' in cache
        assert 'b' in cache
        assert 'c' in cache
        del cache['b']
        assert 'b' not in cache
        assert 'a' in cache
        assert 'c' in cache
        cache['d'] = '4'
        assert 'd' in cache
        assert 'a' in cache
        assert 'c' in cache
        assert 'd' in cache

    def test_contains_with_zero_ttl(self):
        """Key added with zero TTL - should expire immediately."""
        cache = TTLCache(maxsize=10, ttl=0, timer=FakeTimer())
        cache['key'] = 'value'
        assert 'key' not in cache

    def test_contains_with_negative_ttl(self):
        """Key added with negative TTL - should be expired immediately."""
        cache = TTLCache(maxsize=10, ttl=-100, timer=FakeTimer())
        cache['key'] = 'value'
        assert 'key' not in cache

    def test_contains_cache_empty_initially(self):
        """Empty cache - checking for any key should return False."""
        cache = TTLCache(maxsize=10, ttl=100, timer=FakeTimer())
        assert 'any_key' not in cache
        assert 'another_key' not in cache
