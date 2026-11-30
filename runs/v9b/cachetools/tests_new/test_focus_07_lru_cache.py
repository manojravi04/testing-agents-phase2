import pytest
from cachetools.func import lru_cache

def make_counter():
    """Create a function that tracks how many times it's called."""
    calls = []

    def counter(*args, **kwargs):
        calls.append((args, kwargs))
        return args[0]
    return (counter, calls)

def test_lru_cache_with_maxsize_zero():
    """Test behavior with maxsize=0."""

    @lru_cache(maxsize=0)
    def func(x):
        return x * 2
    counter_func, calls = make_counter()
    counter_func(1)
    counter_func(1)
    assert len(calls) == 2
