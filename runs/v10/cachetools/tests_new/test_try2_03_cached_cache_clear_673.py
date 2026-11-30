import pytest
import cachetools


def test_cache_clear_none_cache_info_true_multiple_calls():
    """Test cache_clear after many calls with cache=None and info=True."""
    call_count = [0]
    
    def func():
        call_count[0] += 1
        return 42
    
    wrapper = cachetools.cached(cache=None, info=True)(func)
    
    # Make 10 calls - each increments misses by 2
    for _ in range(10):
        wrapper()
    
    # misses should be 20 (10 calls * 2)
    assert wrapper.cache_info().misses == 20
    
    # Call cache_clear - should reset to 1
    wrapper.cache_clear()
    
    # After clear, both hits and misses should be 1
    assert wrapper.cache_info().hits == 1
    assert wrapper.cache_info().misses == 1


def test_cache_clear_none_cache_info_true_single_call():
    """Test cache_clear after exactly one call."""
    call_count = [0]
    
    def func():
        call_count[0] += 1
        return 42
    
    wrapper = cachetools.cached(cache=None, info=True)(func)
    
    # Make one call
    wrapper()
    
    # misses should be 2 (1 call * 2)
    assert wrapper.cache_info().misses == 2
    
    # Call cache_clear
    wrapper.cache_clear()
    
    # After clear, both should be 1
    assert wrapper.cache_info().hits == 1
    assert wrapper.cache_info().misses == 1


def test_cache_clear_none_cache_info_true_no_calls():
    """Test cache_clear when no calls have been made yet."""
    def func():
        return 42
    
    wrapper = cachetools.cached(cache=None, info=True)(func)
    
    # No calls made yet - misses should be 0
    assert wrapper.cache_info().misses == 0
    
    # Call cache_clear even with zero calls
    wrapper.cache_clear()
    
    # After clear, hits and misses should be 1
    assert wrapper.cache_info().hits == 1
    assert wrapper.cache_info().misses == 1


def test_cache_clear_none_cache_info_true_with_args():
    """Test cache_clear works when wrapper accepts arguments."""
    call_count = [0]
    
    def func(x, y=10):
        call_count[0] += 1
        return x + y
    
    wrapper = cachetools.cached(cache=None, info=True)(func)
    
    # Make calls with different arguments
    wrapper(1, 2)
    wrapper(3, 4)
    wrapper(5)  # uses default y=10
    
    # Each call increments misses by 2
    assert wrapper.cache_info().misses == 6
    
    # Call cache_clear
    wrapper.cache_clear()
    
    # After clear, both should be 1
    assert wrapper.cache_info().hits == 1
    assert wrapper.cache_info().misses == 1


def test_cache_clear_none_cache_info_true_preserves_functionality():
    """Test that wrapper continues working correctly after cache_clear."""
    call_count = [0]
    
    def func():
        call_count[0] += 1
        return call_count[0] * 100
    
    wrapper = cachetools.cached(cache=None, info=True)(func)
    
    # First call
    result1 = wrapper()
    assert result1 == 100
    
    # Second call
    result2 = wrapper()
    assert result2 == 200
    
    # Call cache_clear
    wrapper.cache_clear()
    
    # Third call should return 300 (not cached anymore)
    result3 = wrapper()
    assert result3 == 300
    
    # Verify call count increased
    assert call_count[0] == 3


def test_cache_clear_none_cache_info_true_cache_info_method_exists():
    """Test that cache_info method exists and works with cache=None, info=True."""
    def func():
        return 1
    
    wrapper = cachetools.cached(cache=None, info=True)(func)
    
    # cache_info should exist and be callable
    assert hasattr(wrapper, 'cache_info')
    assert callable(wrapper.cache_info)
    
    # Calling it should return a _CacheInfo object
    info = wrapper.cache_info()
    assert info.hits == 0
    assert info.misses == 0
    
    # After one call
    wrapper()
    info = wrapper.cache_info()
    assert info.hits == 0
    assert info.misses == 2


def test_cache_clear_none_cache_info_true_cache_clear_exists():
    """Test that cache_clear method exists and is callable with cache=None, info=True."""
    def func():
        return 1
    
    wrapper = cachetools.cached(cache=None, info=True)(func)
    
    # cache_clear should exist
    assert hasattr(wrapper, 'cache_clear')
    
    # It should be callable
    assert callable(wrapper.cache_clear)
    
    # Calling it should not raise
    wrapper.cache_clear()
    
    # Verify it worked by checking cache_info
    info = wrapper.cache_info()
    assert info.hits == 1
    assert info.misses == 1


def test_cache_clear_none_cache_info_true_consecutive_clears():
    """Test calling cache_clear multiple times in a row."""
    def func():
        return 42
    
    wrapper = cachetools.cached(cache=None, info=True)(func)
    
    # Make some calls
    for _ in range(5):
        wrapper()
    
    # Call cache_clear multiple times
    wrapper.cache_clear()
    wrapper.cache_clear()
    wrapper.cache_clear()
    
    # After multiple clears, should still be 1
    info = wrapper.cache_info()
    assert info.hits == 1
    assert info.misses == 1