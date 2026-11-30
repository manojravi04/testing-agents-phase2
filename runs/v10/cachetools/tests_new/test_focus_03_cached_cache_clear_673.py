import pytest
import cachetools


def test_cache_clear_with_none_cache_info_true():
    """Test cache_clear when cache=None and info=True.
    
    When cache is None and info is True, the wrapper increments misses by 2
    for each call, and cache_clear sets hits=misses=1.
    """
    call_count = [0]
    
    def func():
        call_count[0] += 1
        return 42
    
    wrapper = cachetools.cached(cache=None, info=True)(func)
    
    # First call
    result = wrapper()
    assert result == 42
    # With cache=None, misses += 2 per call, so misses should be 2
    assert wrapper.cache_info().misses == 2
    
    # Second call - should still increment misses
    result = wrapper()
    assert result == 42
    assert wrapper.cache_info().misses == 4


def test_cache_clear_resets_counters():
    """Test that cache_clear resets hits and misses to 1."""
    call_count = [0]
    
    def func():
        call_count[0] += 1
        return 42
    
    wrapper = cachetools.cached(cache=None, info=True)(func)
    
    # Make some calls to build up counts
    wrapper()
    wrapper()
    wrapper()
    assert wrapper.cache_info().misses == 6  # 3 calls * 2 = 6
    
    # Call cache_clear - should reset to 1
    wrapper.cache_clear()
    
    # After clear, hits and misses should be 1
    info = wrapper.cache_info()
    assert info.hits == 1
    assert info.misses == 1


def test_cache_clear_function_exists():
    """Test that cache_clear method exists and is callable when cache=None, info=True."""
    def func():
        return 1
    
    wrapper = cachetools.cached(cache=None, info=True)(func)
    
    # cache_clear should exist
    assert hasattr(wrapper, 'cache_clear')
    
    # It should be callable
    assert callable(wrapper.cache_clear)
    
    # Calling it should not raise
    wrapper.cache_clear()


def test_cache_clear_does_not_affect_wrapper_functionality():
    """Test that calling cache_clear doesn't break the wrapper function."""
    call_count = [0]
    
    def func():
        call_count[0] += 1
        return call_count[0]
    
    wrapper = cachetools.cached(cache=None, info=True)(func)
    
    # Make some calls
    wrapper()
    wrapper()
    assert call_count[0] == 2
    
    # Call cache_clear
    wrapper.cache_clear()
    
    # Wrapper should still work
    result = wrapper()
    assert result == 3  # Third call


def test_cache_clear_with_info_false():
    """Test that cache_clear exists when info=False, cache=None."""
    def func():
        return 1
    
    wrapper = cachetools.cached(cache=None, info=False)(func)
    
    # cache_clear should exist
    assert hasattr(wrapper, 'cache_clear')
    
    # It should be callable
    assert callable(wrapper.cache_clear)
    
    # Calling it should not raise
    wrapper.cache_clear()


def test_cache_clear_with_cache_object_info_true():
    """Test cache_clear with a real cache object and info=True."""
    cache = {}
    
    def func():
        return 42
    
    wrapper = cachetools.cached(cache=cache, info=True)(func)
    
    # Make some calls
    wrapper()
    wrapper()
    
    # cache_clear should work
    wrapper.cache_clear()
    
    # Cache should be cleared
    assert len(cache) == 0


def test_cache_clear_multiple_calls():
    """Test cache_clear can be called multiple times."""
    call_count = [0]
    
    def func():
        call_count[0] += 1
        return 42
    
    wrapper = cachetools.cached(cache=None, info=True)(func)
    
    # Make calls
    wrapper()
    wrapper()
    assert wrapper.cache_info().misses == 4
    
    # Call cache_clear multiple times
    wrapper.cache_clear()
    wrapper.cache_clear()
    wrapper.cache_clear()
    
    # Should still work
    result = wrapper()
    assert result == 42


def test_cache_clear_with_args_and_kwargs():
    """Test cache_clear works when wrapper is called with arguments."""
    call_count = [0]
    
    def func(a, b, c=None):
        call_count[0] += 1
        return a + b + (c or 0)
    
    wrapper = cachetools.cached(cache=None, info=True)(func)
    
    # Make calls with arguments
    wrapper(1, 2)
    wrapper(3, 4, c=5)
    assert call_count[0] == 2
    
    # cache_clear should work
    wrapper.cache_clear()
    
    # Wrapper should still work with args
    result = wrapper(10, 20, c=30)
    assert result == 60


if __name__ == '__main__':
    pytest.main([__file__, '-v'])