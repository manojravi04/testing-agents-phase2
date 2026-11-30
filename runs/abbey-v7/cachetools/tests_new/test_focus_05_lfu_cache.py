import pytest
from cachetools.func import lfu_cache

def test_lfu_cache_maxsize_zero():
    """Test lfu_cache with maxsize=0 (no caching)."""

    @lfu_cache(maxsize=0)
    def func(x):
        return x * 2
    result = func(5)
    assert result == 10
    result = func(5)
    assert result == 10

def test_lfu_cache_typed_true():
    """Test lfu_cache with typed=True."""

    @lfu_cache(maxsize=2, typed=True)
    def func(x):
        return x * 2
    result = func(5)
    assert result == 10
    result = func(5)
    assert result == 10
    result = func('5')
    assert result == '55'
    result = func(5)
    assert result == 10
