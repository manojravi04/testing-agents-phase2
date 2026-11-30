import pytest
import cachetools

def test_cached_wrapper_none_cache_info_true_cache_info_attributes():
    """Test that cache_info() returns an object with all expected attributes."""

    @cachetools.cached(cache=None, info=True)
    def my_func(x):
        return x * 2
    info = my_func.cache_info()
    assert info.hits is not None
    assert info.misses is not None
    assert info.maxsize is not None
    assert info.currsize is not None

def test_cached_wrapper_none_cache_info_true_cache_info_after_first_call():
    """Test that cache_info shows correct counts after first call."""

    @cachetools.cached(cache=None, info=True)
    def my_func(x):
        return x * 2
    my_func(5)
    info = my_func.cache_info()
    assert info.misses == 2
    assert info.hits == 0

def test_cached_wrapper_none_cache_info_true_cache_info_after_multiple_calls():
    """Test that cache_info correctly tracks multiple calls."""

    @cachetools.cached(cache=None, info=True)
    def my_func(x):
        return x * 2
    my_func(1)
    my_func(2)
    my_func(3)
    info = my_func.cache_info()
    assert info.misses == 6
    assert info.hits == 0

def test_cached_wrapper_none_cache_info_true_cache_clear_resets_counters():
    """Test that cache_clear() resets hits and misses counters."""

    @cachetools.cached(cache=None, info=True)
    def my_func(x):
        return x * 2
    my_func(1)
    my_func(2)
    my_func(3)
    info_before = my_func.cache_info()
    assert info_before.misses == 6
    my_func.cache_clear()
    my_func(4)
    info_after = my_func.cache_info()
    assert info_after.misses == 2
    assert info_after.hits == 0

def test_cached_wrapper_none_cache_info_true_hits_stays_zero():
    """Test that hits counter stays at 0 when cache=None."""

    @cachetools.cached(cache=None, info=True)
    def my_func(x):
        return x * 2
    my_func(1)
    my_func(2)
    my_func(3)
    my_func(1)
    my_func(2)
    info = my_func.cache_info()
    assert info.hits == 0
    assert info.misses == 10

def test_cached_wrapper_none_cache_info_true_with_kwargs_different():
    """Test that different kwargs result in different misses."""

    @cachetools.cached(cache=None, info=True)
    def my_func(a, b=0):
        return a + b
    my_func(1, b=2)
    my_func(1, b=3)
    my_func(1)
    my_func(2, b=3)
    info = my_func.cache_info()
    assert info.misses == 8
    assert info.hits == 0
