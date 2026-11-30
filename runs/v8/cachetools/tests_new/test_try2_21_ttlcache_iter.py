import pytest
from cachetools import TTLCache

class TimeTrackingTimer:
    """Fake timer that tracks time progression."""

    def __init__(self, start_time=0):
        self._time = start_time

    def __call__(self):
        return self._time

    def __enter__(self):
        return self._time

    def __exit__(self, *args):
        pass

    def advance(self, delta):
        """Advance time by delta."""
        self._time += delta

class FixedTimer:
    """Fake timer that returns a fixed value."""

    def __init__(self, value):
        self.value = value

    def __call__(self):
        return self.value

    def __enter__(self):
        return self.value

    def __exit__(self, *args):
        pass

def test_iter_maxsize_boundary():
    """Test iteration when cache is exactly at maxsize."""
    timer = FixedTimer(0)
    cache = TTLCache(maxsize=2, ttl=10, timer=timer)
    cache[1] = 'a'
    cache[2] = 'b'
    result = list(cache)
    assert set(result) == {1, 2}

def test_iter_order_consistency():
    """Test that iteration order is consistent across multiple iterations."""
    timer = FixedTimer(0)
    cache = TTLCache(maxsize=5, ttl=10, timer=timer)
    cache[1] = 'a'
    cache[2] = 'b'
    cache[3] = 'c'
    result1 = list(cache)
    result2 = list(cache)
    result3 = list(cache)
    assert result1 == result2 == result3
    assert len(result1) == 3

def test_iter_small_ttl():
    """Test iteration with very small TTL values."""
    timer = FixedTimer(0)
    cache = TTLCache(maxsize=3, ttl=1, timer=timer)
    cache[1] = 'a'
    cache[2] = 'b'
    result = list(cache)
    assert set(result) == {1, 2}

def test_iter_multiple_operations():
    """Test iteration after multiple add, delete, and update operations."""
    timer = FixedTimer(0)
    cache = TTLCache(maxsize=5, ttl=10, timer=timer)
    cache[1] = 'a'
    cache[2] = 'b'
    cache[3] = 'c'
    del cache[2]
    cache[4] = 'd'
    cache[1] = 'a_new'
    result = list(cache)
    assert set(result) == {1, 3, 4}

def test_iter_items_added_at_different_times():
    """Test iteration with items added at different simulated times."""
    timer = TimeTrackingTimer(0)
    cache = TTLCache(maxsize=5, ttl=10, timer=timer)
    cache[1] = 'a'
    timer.advance(5)
    cache[2] = 'b'
    timer.advance(12)
    cache[3] = 'c'
    result = list(cache)
    assert set(result) == {3}

def test_iter_single_item_cache():
    """Test iteration over cache with exactly one item."""
    timer = FixedTimer(0)
    cache = TTLCache(maxsize=1, ttl=5, timer=timer)
    cache['only'] = 'value'
    result = list(cache)
    assert result == ['only']
