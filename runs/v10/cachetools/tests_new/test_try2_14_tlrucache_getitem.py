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

def test_tlrucache_getitem_cache_full_access_existing():
    """Test accessing existing item when cache is at maxsize."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 100, timer=timer)
    timer(0)
    cache[1] = 100
    cache[2] = 200
    assert cache[1] == 100
    assert len(cache) == 2
    assert 2 in cache

def test_tlrucache_getitem_items_expire_at_different_times():
    """Test multiple items with different expiry times."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + k, timer=timer)
    timer(0)
    cache[1] = 100
    cache[2] = 200
    cache[3] = 300
    assert cache[1] == 100
    assert cache[2] == 200
    assert cache[3] == 300
    timer(1)
    with pytest.raises(KeyError):
        cache[1]
    assert cache[2] == 200
    assert cache[3] == 300
    timer(2)
    with pytest.raises(KeyError):
        cache[2]
    assert cache[3] == 300

def test_tlrucache_getitem_timer_advances_between_operations():
    """Test timer advances between getitem operations."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 5, timer=timer)
    timer(0)
    cache[1] = 100
    timer.advance(3)
    assert timer() == 3
    assert cache[1] == 100
    timer.advance(3)
    assert timer() == 6
    with pytest.raises(KeyError):
        cache[1]

def test_tlrucache_getitem_consistency_check():
    """Test that different observation methods agree on item presence."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=timer)
    timer(0)
    cache[1] = 100
    present = 1 in cache
    try:
        cache[1]
        found = True
    except KeyError:
        found = False
    assert found == present
    assert (1 in list(cache)) == present
    timer(11)
    present = 1 in cache
    try:
        cache[1]
        found = True
    except KeyError:
        found = False
    assert found == present
    assert (1 in list(cache)) == present

def test_tlrucache_getitem_ttu_zero():
    """Test with ttu that returns 0 (expires immediately)."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: 0, timer=timer)
    timer(0)
    cache[1] = 100
    timer(0.001)
    with pytest.raises(KeyError):
        cache[1]

def test_tlrucache_getitem_ttu_negative():
    """Test with ttu that returns negative value (already expired at t=0)."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: -10, timer=timer)
    timer(0)
    cache[1] = 100
    with pytest.raises(KeyError):
        cache[1]

def test_tlrucache_getitem_lru_order_after_expiry():
    """Test LRU order is maintained after expired items are removed."""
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
    _ = cache[3]
    cache[4] = 4
    assert cache[3] == 3
    assert cache[4] == 4
    assert 1 not in cache

def test_tlrucache_getitem_maxsize_one():
    """Test with maxsize=1 edge case."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: t + 100, timer=timer)
    timer(0)
    cache[1] = 100
    assert cache[1] == 100
    cache[2] = 200
    assert cache[2] == 200
    assert 1 not in cache
    assert len(cache) == 1
