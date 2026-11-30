"""Tests for the cached decorator focusing on unchecked lines."""
from cachetools import cached, LRUCache

def test_cached_info_true_has_cache_attribute():
    """Test that info=True makes cache info accessible."""

    @cached(cache=LRUCache(maxsize=2), info=True)
    def func(x):
        return x * 2
    func(1)
    assert hasattr(func, 'cache')

def test_cached_basic_caching():
    """Test basic caching functionality."""

    @cached(cache=LRUCache(maxsize=10), info=True)
    def func(x):
        return x * 2
    result1 = func(1)
    assert result1 == 2
    result2 = func(1)
    assert result2 == 2

def test_cached_with_different_cache_types():
    """Test decorator works with different cache implementations."""
    from cachetools import TTLCache

    @cached(cache=TTLCache(maxsize=2, ttl=100), info=True)
    def func(x):
        return x * 2
    result = func(1)
    assert result == 2

def test_cached_miss_returns_computed_value():
    """Test that cache miss returns the computed (cached) value."""

    @cached(cache=LRUCache(maxsize=2), info=True)
    def func(x):
        return x * 2
    result1 = func(5)
    assert result1 == 10
    result2 = func(5)
    assert result2 == 10
