import pytest
import random
from cachetools.func import rr_cache

def test_rr_cache_basic():
    """Test basic rr_cache with default maxsize."""

    @rr_cache(maxsize=3)
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(1) == 2
    assert func(2) == 4
    assert func(2) == 4
    assert func(3) == 6
    assert func(3) == 6
    assert func(4) == 8

def test_rr_cache_maxsize_none():
    """Test rr_cache with maxsize=None (unbounded cache)."""

    @rr_cache(maxsize=None)
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(2) == 4
    assert func(3) == 6
    assert func(1) == 2

def test_rr_cache_maxsize_zero():
    """Test rr_cache with maxsize=0 (no caching)."""

    @rr_cache(maxsize=0)
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(1) == 2
    assert func(2) == 4
    assert func(2) == 4
