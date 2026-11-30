"""Tests for rr_cache decorator focusing on unchecked lines."""
import pytest
import cachetools.func
from cachetools.func import rr_cache

def test_rr_cache_custom_maxsize_5():
    """Test custom maxsize=5 works correctly."""

    @rr_cache(maxsize=5)
    def func(x):
        return x * 2
    for i in range(5):
        func(i)
    assert len(func.cache) == 5

def test_rr_cache_custom_maxsize_5_after_overflow():
    """Test cache size stays at 5 after exceeding maxsize."""

    @rr_cache(maxsize=5)
    def func(x):
        return x * 2
    for i in range(7):
        func(i)
    assert len(func.cache) == 5

def test_rr_cache_maxsize_zero():
    """Test maxsize=0 means no caching."""

    @rr_cache(maxsize=0)
    def func(x):
        return x * 2
    func(1)
    func(2)
    assert len(func.cache) == 0

def test_rr_cache_maxsize_one():
    """Test maxsize=1 keeps only one entry."""

    @rr_cache(maxsize=1)
    def func(x):
        return x * 2
    func(1)
    func(2)
    assert len(func.cache) == 1
    assert func(2) == 4
