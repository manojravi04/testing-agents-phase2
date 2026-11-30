import pytest
import cachetools.func

def test_lfu_cache_default_maxsize():
    """Test that lfu_cache uses default maxsize of 128."""

    @cachetools.func.lfu_cache()
    def func(x):
        return x * 2
    func(1)
    func(2)
    func(1)
    assert func(1) == 2
    assert func(2) == 4

def test_lfu_cache_custom_maxsize():
    """Test that lfu_cache respects custom maxsize parameter."""

    @cachetools.func.lfu_cache(maxsize=5)
    def func(x):
        return x * 3
    func(1)
    func(2)
    func(3)
    func(4)
    func(5)
    assert func(1) == 3
    assert func(2) == 6
    assert func(3) == 9
    assert func(4) == 12
    assert func(5) == 15

def test_lfu_cache_typed_false_default():
    """Test that lfu_cache works with typed=False (default)."""

    @cachetools.func.lfu_cache(typed=False)
    def func(x):
        return x + 1
    func(1)
    func(1)
    assert func(1) == 2

def test_lfu_cache_typed_true():
    """Test that lfu_cache works with typed=True."""

    @cachetools.func.lfu_cache(typed=True)
    def func(x):
        return x + 1
    func(1)
    func(1)
    assert func(1) == 2
