import pytest
from cachetools import func

def test_default_maxsize_is_128():
    """Test that default maxsize is 128 as documented in signature."""
    call_count = [0]

    @func.rr_cache
    def f(x):
        call_count[0] += 1
        return x * 2
    for i in range(128):
        f(i)
    assert len(f.cache) == 128
    assert call_count[0] == 128

def test_default_maxsize_exactly_128_then_evict():
    """Test that cache size is exactly 128 when calling with default."""
    call_count = [0]

    @func.rr_cache
    def f(x):
        call_count[0] += 1
        return x
    for i in range(128):
        f(i)
    assert len(f.cache) == 128
    f(129)
    assert len(f.cache) == 128
    assert call_count[0] == 129

def test_callable_maxsize_invoked_once():
    """Test that callable maxsize is invoked once during decoration."""
    call_count = [0]

    def my_callable(x):
        call_count[0] += 1
        return 128

    @func.rr_cache(maxsize=my_callable)
    def f(x):
        return x * 2
    assert call_count[0] == 1

def test_rr_cache_none_maxsize_unbounded():
    """Test that None maxsize disables caching (unbounded)."""

    @func.rr_cache(maxsize=None)
    def f(x):
        return x
    for i in range(100):
        f(i)
    assert len(f.cache) == 100

def test_rr_cache_maxsize_zero():
    """Test edge case with maxsize=0."""

    @func.rr_cache(maxsize=0)
    def f(x):
        return x
    f(1)
    assert len(f.cache) == 0

def test_rr_cache_maxsize_one():
    """Test edge case with maxsize=1."""

    @func.rr_cache(maxsize=1)
    def f(x):
        return x
    f(1)
    assert len(f.cache) == 1
    f(2)
    assert len(f.cache) == 1

def test_rr_cache_default_decorator_form():
    """Test decorator used without parentheses (default maxsize)."""
    call_count = [0]

    @func.rr_cache
    def f(x):
        call_count[0] += 1
        return x
    for i in range(129):
        f(i)
    assert len(f.cache) == 128
    assert call_count[0] == 129
