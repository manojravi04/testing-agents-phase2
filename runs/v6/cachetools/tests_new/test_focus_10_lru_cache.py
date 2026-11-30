import pytest
from cachetools.func import lru_cache

def test_lru_cache_basic():
    """Test basic LRU caching with default maxsize."""

    @lru_cache()
    def foo(x):
        return x * 2
    assert foo(1) == 2
    assert foo(1) == 2
    assert foo(2) == 4

def test_lru_cache_custom_maxsize():
    """Test LRU caching with custom maxsize."""

    @lru_cache(maxsize=3)
    def bar(x):
        return x * 2
    bar(1)
    bar(2)
    bar(3)
    bar(4)
    assert bar(1) == 2
    assert bar(4) == 8

def test_lru_cache_maxsize_zero():
    """Test LRU cache with maxsize=0 (should not cache anything)."""

    @lru_cache(maxsize=0)
    def baz(x):
        return x * 2
    result1 = baz(1)
    result2 = baz(1)
    assert result1 == 2
    assert result2 == 2

def test_lru_cache_maxsize_one():
    """Test LRU cache with maxsize=1."""

    @lru_cache(maxsize=1)
    def qux(x):
        return x * 2
    qux(1)
    qux(2)
    assert qux(1) == 2
    assert qux(2) == 4

def test_lru_cache_none_maxsize():
    """Test LRU cache with maxsize=None (unlimited cache)."""

    @lru_cache(maxsize=None)
    def unlimited(x):
        return x * 2
    unlimited(1)
    unlimited(2)
    unlimited(3)
    assert unlimited(1) == 2
    assert unlimited(2) == 4
    assert unlimited(3) == 6
