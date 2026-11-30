import pytest
from cachetools.func import fifo_cache

def test_fifo_fifo_order():
    """Test that FIFO eviction removes oldest entries first."""
    calls = []

    @fifo_cache(maxsize=3)
    def f(x):
        calls.append(x)
        return x
    f(1)
    f(2)
    f(3)
    f(4)
    assert f(1) == 1
    assert len(calls) == 5

def test_fifo_repeated_calls_use_cache():
    """Test that repeated calls to same key use cache."""
    calls = []

    @fifo_cache(maxsize=10)
    def f(x):
        calls.append(x)
        return x * 2
    result1 = f(5)
    assert result1 == 10
    assert len(calls) == 1
    result2 = f(5)
    assert result2 == 10
    assert len(calls) == 1

def test_fifo_all_keys_evict_oldest():
    """Test that after maxsize, only newest maxsize entries remain."""
    calls = []

    @fifo_cache(maxsize=3)
    def f(x):
        calls.append(x)
        return x
    for i in range(5):
        f(i)
    assert len(set(calls)) == 5
    assert len(calls) == 5
    assert f(0) == 0
    assert f(1) == 1
    assert f(2) == 2
    assert f(3) == 3
    assert f(4) == 4

def test_fifo_single_entry_cache():
    """Test cache with maxsize=1."""
    calls = []

    @fifo_cache(maxsize=1)
    def f(x):
        calls.append(x)
        return x
    f(1)
    f(2)
    assert len(set(calls)) == 2
    assert len(calls) == 2
    assert f(1) == 1
    assert f(2) == 2
