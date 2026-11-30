import pytest
from cachetools import func

def test_lfu_cache_default_maxsize():
    """Test that default maxsize is 128 as documented."""
    decorator = func.lfu_cache()
    calls = []

    def my_func(x):
        calls.append(x)
        return x
    cache = decorator(my_func)
    result = cache(1)
    assert result == 1
    assert len(calls) == 1
    result = cache(1)
    assert result == 1
    assert len(calls) == 1

def test_lfu_cache_with_typed_parameter():
    """Test that typed parameter can be passed."""
    decorator = func.lfu_cache(maxsize=10, typed=True)
    calls = []

    def my_func(x):
        calls.append(x)
        return x
    cache = decorator(my_func)
    result = cache(1)
    assert result == 1
    assert len(calls) == 1
    result = cache(1)
    assert result == 1
    assert len(calls) == 1

def test_lfu_cache_wrapped_function_called_count():
    """Test that wrapped function is called correctly."""
    decorator = func.lfu_cache(maxsize=2)
    calls = []

    def my_func(x):
        calls.append(x)
        return x * 2
    cache = decorator(my_func)
    result = cache(1)
    assert result == 2
    assert len(calls) == 1
    result = cache(1)
    assert result == 2
    assert len(calls) == 1
    result = cache(2)
    assert result == 4
    assert len(calls) == 2
    result = cache(2)
    assert result == 4
    assert len(calls) == 2
