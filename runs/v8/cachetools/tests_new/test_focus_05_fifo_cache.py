import pytest
from cachetools.func import fifo_cache

def test_fifo_cache_default_maxsize_caches_correctly():
    """Test that default maxsize=128 works and caches results."""
    calls = []

    @fifo_cache()
    def func(x):
        calls.append(x)
        return x * 2
    assert func(1) == 2
    assert len(calls) == 1
    assert func(1) == 2
    assert len(calls) == 1

def test_fifo_cache_default_maxsize_evicts_on_exceed():
    """Test that default maxsize=128 properly evicts oldest entries."""
    calls = []
    cache_info = []

    @fifo_cache()
    def func(x):
        calls.append(x)
        return x * 2
    for i in range(129):
        func(i)
    assert len(calls) == 129
    assert func(0) == 0
    assert len(calls) == 130

def test_fifo_cache_maxsize_zero():
    """Test with maxsize=0 - no caching should occur."""
    calls = []

    @fifo_cache(maxsize=0)
    def func(x):
        calls.append(x)
        return x * 2
    assert func(1) == 2
    assert len(calls) == 1
    assert func(2) == 4
    assert len(calls) == 2
    assert func(1) == 2
    assert len(calls) == 3

def test_fifo_cache_typed_false():
    """Test fifo_cache with typed=False (default)."""
    calls = []

    @fifo_cache(typed=False)
    def func(x):
        calls.append(x)
        return x * 2
    assert func(1) == 2
    assert func(1) == 2
    assert len(calls) == 1
