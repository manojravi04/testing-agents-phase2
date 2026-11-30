import pytest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing TLRUCache."""

    def __init__(self, start_time=0):
        self._time = start_time

    def __call__(self):
        return self._time

    def advance(self, delta):
        self._time += delta

class TestTLRUCacheGetItem:
    """Tests for TLRUCache.__getitem__ focusing on expiration and missing keys."""

    def test_missing_key_raises_keyerror(self):
        """When key doesn't exist, KeyError is raised."""
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 10, timer=FakeTimer())
        with pytest.raises(KeyError):
            cache['nonexistent']

    def test_valid_key_returns_value(self):
        """Setting and getting a valid key returns the value."""
        cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 10, timer=FakeTimer())
        cache['key'] = 'value'
        assert cache['key'] == 'value'
