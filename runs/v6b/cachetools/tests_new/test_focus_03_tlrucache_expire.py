import pytest
from cachetools import TLRUCache

class FakeTimer:
    """A fake timer that can be controlled for testing."""

    def __init__(self, start=0):
        self._current = start

    def __call__(self):
        return self._current

    def advance(self, seconds):
        self._current += seconds

def test_expire_items_not_expired():
    """Test that non-expired items are not removed."""
    timer = FakeTimer(0)
    cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=timer)
    cache[1] = 'value1'
    cache[2] = 'value2'
    expired = cache.expire(timer())
    assert expired == []
    assert cache[1] == 'value1'
    assert cache[2] == 'value2'

def test_expire_partial_expiration():
    """Test that only expired items are removed."""
    timer = FakeTimer(0)
    cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=timer)
    cache[1] = 'value1'
    cache[2] = 'value2'
    cache[3] = 'value3'
    timer.advance(50)
    expired = cache.expire(timer())
    assert len(expired) == 0
    assert cache[1] == 'value1'
    assert cache[2] == 'value2'
    assert cache[3] == 'value3'

def test_expire_returns_tuples():
    """Test that expire returns (key, value) tuples."""
    timer = FakeTimer(0)
    cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 10, timer=timer)
    cache[1] = 'value1'
    timer.advance(15)
    expired = cache.expire(timer())
    assert len(expired) == 1
    assert isinstance(expired[0], tuple)
    assert expired[0][0] == 1
    assert expired[0][1] == 'value1'

def test_expire_multiple_items():
    """Test expire with multiple items expiring."""
    timer = FakeTimer(0)
    cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 10, timer=timer)
    cache[1] = 'value1'
    cache[2] = 'value2'
    cache[3] = 'value3'
    timer.advance(15)
    expired = cache.expire(timer())
    assert len(expired) == 3
    assert (1, 'value1') in expired
    assert (2, 'value2') in expired
    assert (3, 'value3') in expired
    with pytest.raises(KeyError):
        _ = cache[1]
    with pytest.raises(KeyError):
        _ = cache[2]
    with pytest.raises(KeyError):
        _ = cache[3]

def test_expire_empty_cache():
    """Test expire on empty cache."""
    timer = FakeTimer(0)
    cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: t + 100, timer=timer)
    expired = cache.expire(timer())
    assert expired == []
