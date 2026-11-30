import pytest
from cachetools.func import fifo_cache

def test_fifo_cache_default_maxsize():
    """Test fifo_cache with default maxsize=128."""

    @fifo_cache()
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(1) == 2

def test_fifo_cache_custom_maxsize():
    """Test fifo_cache with custom maxsize."""

    @fifo_cache(maxsize=5)
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(2) == 4
    assert func(3) == 6
    assert func(4) == 8
    assert func(5) == 10
    assert func(6) == 12
