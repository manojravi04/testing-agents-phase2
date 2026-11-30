"""Tests for the cached decorator focusing on reaching lines 30 and 31."""
from cachetools import cached, LRUCache, TTLCache

def test_cached_miss_returns_computed_value():
    """Test that cache miss returns the computed (cached) value."""

    @cached(cache=LRUCache(maxsize=2), info=True)
    def func(x):
        return x * 2
    result1 = func(1)
    assert result1 == 2
    result2 = func(1)
    assert result2 == 2
