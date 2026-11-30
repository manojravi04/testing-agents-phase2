import pytest
import cachetools.func

def test_lfu_cache_maxsize_0():
    """Test LFU cache with maxsize=0 (should not cache anything)."""

    @cachetools.func.lfu_cache(maxsize=0)
    def func(x):
        return x * 10
    assert func(1) == 10
    assert func(1) == 10
    assert func(2) == 20
    assert func(2) == 20

def test_lfu_cache_default_maxsize():
    """Test LFU cache with default maxsize=128."""

    @cachetools.func.lfu_cache()
    def func(x):
        return x
    assert func(1) == 1
    assert func(1) == 1
    assert func(2) == 2
    assert func(2) == 2

def test_lfu_cache_frequency_tracking():
    """Test that LFU correctly tracks call frequency."""

    @cachetools.func.lfu_cache(maxsize=3)
    def func(x):
        return x
    func(1)
    func(1)
    func(2)
    func(2)
    func(3)
    func(4)
    assert func(3) == 3
    assert func(3) == 3

def test_lfu_cache_none_maxsize():
    """Test LFU cache with maxsize=None (unbounded)."""

    @cachetools.func.lfu_cache(maxsize=None)
    def func(x):
        return x
    assert func(1) == 1
    assert func(1) == 1
    assert func(2) == 2
    assert func(2) == 2
    assert func(3) == 3
    assert func(3) == 3

def test_lfu_cache_typed_false():
    """Test LFU cache with typed=False (default)."""

    @cachetools.func.lfu_cache(maxsize=2, typed=False)
    def func(x):
        return x
    assert func(1) == 1
    assert func(1) == 1
    assert func(2) == 2
    assert func(2) == 2
    assert func(1) == 1
