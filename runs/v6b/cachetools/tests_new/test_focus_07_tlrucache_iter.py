import pytest
from cachetools import TLRUCache


class FakeTimer:
    """A fake timer that can be controlled for testing."""
    
    def __init__(self, start_time=0):
        self._time = start_time
    
    def __enter__(self):
        return self._time
    
    def __exit__(self, *args):
        pass
    
    def __call__(self):
        return self._time
    
    def set_time(self, t):
        self._time = t
    
    def reset(self):
        self._time = 0


def test_iter_returns_valid_items():
    """Items within TTL should be yielded when iterating."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100, timer=timer)
    cache[1] = 1
    cache[2] = 2
    # Both items are valid (TTL=100, timer=0, so expires at 100)
    # Expected: [1, 2]
    assert list(cache) == [1, 2]


def test_iter_excludes_expired_items():
    """Items past their TTL should not be yielded."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 10, timer=timer)
    cache[1] = 1
    timer.set_time(20)  # Now 20 seconds past creation, TTL was 10
    # Item expires at time 10, current time is 20
    # Expected: [] (item is expired)
    assert list(cache) == []


def test_iter_excludes_removed_items():
    """Removed items should not be yielded."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100, timer=timer)
    cache[1] = 1
    del cache[1]  # Remove the item
    # Item is removed, so should not appear in iteration
    # Expected: []
    assert list(cache) == []


def test_iter_mixed_valid_and_expired():
    """Only valid items should be yielded when some are expired."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 10, timer=timer)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    timer.set_time(5)  # All items still valid (TTL=10, time=5)
    # Expected: [1, 2, 3]
    assert list(cache) == [1, 2, 3]
    
    timer.set_time(15)  # All items expired (TTL=10, time=15)
    # Expected: []
    assert list(cache) == []


def test_iter_empty_cache():
    """Empty cache should yield nothing."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100, timer=timer)
    # Expected: []
    assert list(cache) == []


def test_iter_single_valid_item():
    """Single valid item should be yielded."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100, timer=timer)
    cache[1] = 1
    # Expected: [1]
    assert list(cache) == [1]


def test_iter_multiple_operations():
    """Items added at different times should be handled correctly."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 100, timer=timer)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    # All items valid, TTL=100, time=0
    # Expected: [1, 2, 3]
    assert list(cache) == [1, 2, 3]
    
    timer.set_time(50)  # All still valid (TTL=100, time=50)
    # Expected: [1, 2, 3]
    assert list(cache) == [1, 2, 3]
    
    timer.set_time(150)  # All expired (TTL=100, time=150)
    # Expected: []
    assert list(cache) == []


def test_iter_with_ttu_boundary():
    """Test behavior when time is just past TTL."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 10, timer=timer)
    cache[1] = 1
    timer.set_time(10)  # Exactly at TTL boundary
    # Item expires at time 10, current time is 10
    # TTL means item is valid until time 10
    # Expected: depends on whether boundary is inclusive
    # Based on typical TTL semantics, should be excluded
    assert list(cache) == []


def test_iter_with_ttu_just_before_boundary():
    """Test behavior when time is just before TTL."""
    timer = FakeTimer()
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: t + 10, timer=timer)
    cache[1] = 1
    timer.set_time(9)  # Just before TTL boundary
    # Item expires at time 10, current time is 9
    # Expected: [1]
    assert list(cache) == [1]