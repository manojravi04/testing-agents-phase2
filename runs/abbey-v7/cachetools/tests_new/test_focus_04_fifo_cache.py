import pytest
import cachetools.func

def test_fifo_cache_maxsize_1():
    """Test fifo_cache with maxsize=1 (boundary test)."""

    @cachetools.func.fifo_cache(1)
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(2) == 4
    assert func(1) == 2

def test_fifo_cache_maxsize_2():
    """Test fifo_cache with maxsize=2."""

    @cachetools.func.fifo_cache(2)
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(2) == 4
    assert func(1) == 2

def test_fifo_cache_maxsize_0():
    """Test fifo_cache with maxsize=0."""

    @cachetools.func.fifo_cache(0)
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(1) == 2

def test_fifo_cache_exceeds_maxsize():
    """Test fifo_cache when number of calls exceeds maxsize."""

    @cachetools.func.fifo_cache(3)
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(2) == 4
    assert func(3) == 6
    assert func(4) == 8
    assert func(1) == 2

def test_fifo_cache_typed_false():
    """Test fifo_cache with typed=False (default)."""

    @cachetools.func.fifo_cache(maxsize=2, typed=False)
    def func(x):
        return x * 2
    assert func(5) == 10
    assert func(5) == 10
    assert func(5) == 10
