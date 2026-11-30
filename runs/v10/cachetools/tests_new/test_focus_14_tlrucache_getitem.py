"""Tests for TLRUCache.__getitem__ focusing on unchecked lines."""
import math
import pytest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing."""

    def __init__(self, start=0):
        self.current = start

    def __call__(self, t=None):
        if t is not None:
            self.current = t
        return self.current

    def advance(self, delta):
        self.current += delta

def test_tlrucache_getitem_exactly_at_expiry():
    """Test item at exact expiration boundary - timer() <= expires should be True."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 5, timer=timer)
    timer(0)
    cache[1] = 100
    timer(5)
    assert cache[1] == 100
    timer(6)
    with pytest.raises(KeyError):
        cache[1]

def test_tlrucache_getitem_lru_order():
    """Test LRU behavior with TLRU."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=timer)
    timer(0)
    cache[1] = 1
    cache[2] = 2
    _ = cache[1]
    cache[3] = 3
    assert cache[1] == 1
    assert cache[3] == 3
    assert 2 not in cache

def test_tlrucache_getitem_multiple_accesses():
    """Test multiple accesses affect LRU order."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=timer)
    timer(0)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    _ = cache[1]
    _ = cache[2]
    cache[4] = 4
    assert cache[1] == 1
    assert cache[2] == 2
    assert cache[4] == 4
    assert 3 not in cache

def test_tlrucache_getitem_cache_getitem_param():
    """Test cache_getitem parameter behavior."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=timer)
    timer(0)
    cache[1] = 100
    assert cache[1] == 100
    assert cache[1] is not None
