import pytest
import cachetools.func

def test_rr_cache_none_maxsize():
    """Test rr_cache with maxsize=None returns an unbounded cache."""

    @cachetools.func.rr_cache(maxsize=None)
    def f(x):
        return x * 2
    assert f(1) == 2
    assert f(1) == 2
    assert f(2) == 4
    assert f(2) == 4
    assert f(3) == 6

def test_rr_cache_default_maxsize():
    """Test rr_cache with default maxsize=128."""

    @cachetools.func.rr_cache()
    def f(x):
        return x * 2
    assert f(1) == 2
    assert f(2) == 4
    assert f(3) == 6
    assert f(1) == 2

def test_rr_cache_maxsize_one():
    """Test rr_cache with maxsize=1 stores only one item."""

    @cachetools.func.rr_cache(maxsize=1)
    def f(x):
        return x * 2
    assert f(1) == 2
    assert f(1) == 2
    assert f(2) == 4
    assert f(2) == 4

def test_rr_cache_maxsize_zero():
    """Test rr_cache with maxsize=0 (edge case)."""

    @cachetools.func.rr_cache(maxsize=0)
    def f(x):
        return x * 2
    assert f(1) == 2
    assert f(1) == 2

def test_rr_cache_typed_false():
    """Test rr_cache with typed=False (default)."""

    @cachetools.func.rr_cache(typed=False)
    def f(x):
        return x * 2
    assert f(1) == 2
    assert f(1) == 2
    assert f(2) == 4
    assert f(2) == 4

def test_rr_cache_typed_true():
    """Test rr_cache with typed=True."""

    @cachetools.func.rr_cache(typed=True)
    def f(x):
        return x * 2
    assert f(1) == 2
    assert f(1) == 2
    assert f(2) == 4
    assert f(2) == 4

def test_rr_cache_multiple_calls():
    """Test rr_cache behavior with multiple calls and cache eviction."""

    @cachetools.func.rr_cache(maxsize=3)
    def f(x):
        return x * 2
    assert f(1) == 2
    assert f(2) == 4
    assert f(3) == 6
    assert f(4) == 8
    assert f(5) == 10
    assert f(1) == 2
    assert f(2) == 4
    assert f(3) == 6
    assert f(4) == 8
    assert f(5) == 10
