"""Tests for rr_cache decorator focusing on unchecked lines."""
import pytest
import cachetools.func
from cachetools.func import rr_cache

def test_rr_cache_multiple_operations_sequence():
    """Test cache behavior with longer sequence of operations."""

    @rr_cache(maxsize=5)
    def func(x):
        return x * 2
    for i in range(5):
        func(i)
    assert len(func.cache) == 5
    for i in range(5, 8):
        func(i)
    assert len(func.cache) == 5
    for i in range(8, 13):
        func(i)
    assert len(func.cache) == 5

def test_rr_cache_cache_hits_and_misses():
    """Test that cache properly returns cached and non-cached values."""
    call_count = [0]

    @rr_cache(maxsize=3)
    def func(x):
        call_count[0] += 1
        return x * 2
    result1 = func(1)
    assert result1 == 2
    assert call_count[0] == 1
    result2 = func(1)
    assert result2 == 2
    assert call_count[0] == 1
    result3 = func(2)
    assert result3 == 4
    assert call_count[0] == 2
    result4 = func(2)
    assert result4 == 4
    assert call_count[0] == 2

def test_rr_cache_maxsize_small_values():
    """Test with very small maxsize values."""

    @rr_cache(maxsize=2)
    def func(x):
        return x * 2
    func(1)
    func(2)
    assert len(func.cache) == 2
    func(3)
    assert len(func.cache) == 2
    assert func(3) == 6
