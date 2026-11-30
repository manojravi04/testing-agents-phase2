import pytest
import cachetools.func

def test_fifo_cache_none_maxsize():
    """Test fifo_cache with maxsize=None (unlimited cache)."""

    @cachetools.func.fifo_cache(maxsize=None)
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(1) == 2
    assert func(2) == 4
    assert func(2) == 4
