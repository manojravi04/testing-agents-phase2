import pytest
import random
from cachetools.func import rr_cache

def test_rr_cache_callable_maxsize_none():
    """Test that maxsize=None creates an unbounded cache."""

    @rr_cache(maxsize=None)
    def func():
        return 1
    assert func() == 1
    assert func() == 1

def test_rr_cache_callable_maxsize_zero():
    """Test that maxsize=0 creates a cache with no storage."""
    call_count = [0]

    @rr_cache(maxsize=0)
    def func():
        call_count[0] += 1
        return call_count[0]
    assert func() == 1
    assert func() == 2
    assert func() == 3
    assert call_count[0] == 3

def test_rr_cache_callable_maxsize_one():
    """Test that maxsize=1 creates a cache that stores only one result."""
    call_count = [0]

    @rr_cache(maxsize=1)
    def func():
        call_count[0] += 1
        return call_count[0]
    assert func() == 1
    assert call_count[0] == 1
    assert func() == 1
    assert call_count[0] == 1
    assert func() == 1
    assert call_count[0] == 1
