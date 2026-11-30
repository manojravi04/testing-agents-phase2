import pytest
from cachetools.func import fifo_cache

def test_fifo_maxsize_zero():
    """Test maxsize=0 - cache should not store anything."""
    calls = []

    @fifo_cache(maxsize=0)
    def f(x):
        calls.append(x)
        return x
    for i in range(5):
        result = f(i)
        assert result == i
    assert len(calls) == 5
    assert len(set(calls)) == 5

def test_fifo_maxsize_none():
    """Test maxsize=None - unbounded cache."""
    calls = []

    @fifo_cache(maxsize=None)
    def f(x):
        calls.append(x)
        return x
    for i in range(10):
        f(i)
    assert len(set(calls)) == 10
    assert len(calls) == 10
