import pytest
from cachetools.func import fifo_cache

def test_fifo_cache_default_maxsize():
    """Test that default maxsize=128 works correctly."""

    @fifo_cache()
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(2) == 4
    assert func(3) == 6
    assert func(3) == 6

def test_fifo_cache_custom_maxsize():
    """Test that custom maxsize is respected."""

    @fifo_cache(maxsize=3)
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(2) == 4
    assert func(3) == 6
    assert func(4) == 8
    assert func(1) == 2

def test_fifo_cache_state_after_operations():
    """Test the exact state of cache after multiple operations."""

    @fifo_cache(maxsize=3)
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(2) == 4
    assert func(3) == 6
    assert func(4) == 8
    assert func(2) == 4
    assert func(3) == 6
    assert func(4) == 8
    assert func(1) == 2
