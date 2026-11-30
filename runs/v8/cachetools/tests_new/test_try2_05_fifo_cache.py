import pytest
from cachetools.func import fifo_cache

def test_fifo_cache_default_maxsize_128_boundary():
    """Test that exactly 128 items fit with default maxsize=128."""
    calls = []

    @fifo_cache()
    def func(x):
        calls.append(x)
        return x * 2
    for i in range(128):
        func(i)
    assert len(calls) == 128
    for i in range(128):
        assert func(i) == i * 2
        assert len(calls) == 128

def test_fifo_cache_default_maxsize_129_evicts_one():
    """Test that 129 items evicts exactly one oldest entry."""
    calls = []

    @fifo_cache()
    def func(x):
        calls.append(x)
        return x * 2
    for i in range(129):
        func(i)
    assert len(calls) == 129
    assert func(0) == 0
    assert len(calls) == 130

def test_fifo_cache_default_maxsize_127_all_cached():
    """Test that 127 items all stay cached with default maxsize=128."""
    calls = []

    @fifo_cache()
    def func(x):
        calls.append(x)
        return x * 2
    for i in range(127):
        func(i)
    assert len(calls) == 127
    for i in range(127):
        assert func(i) == i * 2
        assert len(calls) == 127
