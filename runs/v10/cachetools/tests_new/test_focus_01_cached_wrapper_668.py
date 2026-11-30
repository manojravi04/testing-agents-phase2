import pytest
import cachetools


def test_cached_wrapper_none_cache_info_true_calls_function():
    """Test that wrapper calls the wrapped function when cache=None and info=True."""
    calls = []
    
    @cachetools.cached(cache=None, info=True)
    def my_func(x):
        calls.append(x)
        return x * 2
    
    assert my_func(5) == 10
    assert calls == [5]
    assert my_func(5) == 10  # Should still call since cache=None


def test_cached_wrapper_none_cache_info_true_return_value():
    """Test that wrapper returns correct value when cache=None and info=True."""
    @cachetools.cached(cache=None, info=True)
    def my_func(x):
        return x + 10
    
    assert my_func(5) == 15
    assert my_func(10) == 20
    assert my_func(0) == 10


def test_cached_wrapper_none_cache_info_true_multiple_calls():
    """Test that wrapper handles multiple calls correctly when cache=None and info=True."""
    call_count = [0]
    
    @cachetools.cached(cache=None, info=True)
    def my_func():
        call_count[0] += 1
        return call_count[0]
    
    assert my_func() == 1
    assert my_func() == 2
    assert my_func() == 3
    assert my_func() == 4


def test_cached_wrapper_none_cache_info_true_with_kwargs():
    """Test that wrapper handles keyword arguments when cache=None and info=True."""
    @cachetools.cached(cache=None, info=True)
    def my_func(a, b=1):
        return a + b
    
    assert my_func(1) == 2
    assert my_func(1, b=2) == 3
    assert my_func(2, b=3) == 5


def test_cached_wrapper_none_cache_info_true_with_args_and_kwargs():
    """Test that wrapper handles mixed arguments when cache=None and info=True."""
    @cachetools.cached(cache=None, info=True)
    def my_func(a, *args, b=0, **kwargs):
        return a + sum(args) + b + sum(kwargs.values())
    
    assert my_func(1) == 1
    assert my_func(1, 2, 3) == 6
    assert my_func(1, 2, 3, b=4) == 10
    assert my_func(1, 2, 3, c=5) == 11
    assert my_func(1, 2, 3, b=4, c=5) == 15


def test_cached_wrapper_none_cache_info_true_exception_propagation():
    """Test that wrapper propagates exceptions from wrapped function when cache=None and info=True."""
    @cachetools.cached(cache=None, info=True)
    def my_func(x):
        raise ValueError(f"Error for {x}")
    
    with pytest.raises(ValueError, match="Error for 5"):
        my_func(5)


def test_cached_wrapper_none_cache_info_true_with_nested_calls():
    """Test that wrapper works with nested function calls when cache=None and info=True."""
    results = []
    
    @cachetools.cached(cache=None, info=True)
    def inner(x):
        return x * 2
    
    @cachetools.cached(cache=None, info=True)
    def outer(x):
        return inner(x) + 1
    
    assert outer(5) == 11
    assert outer(10) == 21


def test_cached_wrapper_none_cache_info_true_with_class_method():
    """Test that wrapper works with class methods when cache=None and info=True."""
    class MyClass:
        @cachetools.cached(cache=None, info=True)
        def method(self, x):
            return x * 3
    
    obj = MyClass()
    assert obj.method(5) == 15
    assert obj.method(10) == 30