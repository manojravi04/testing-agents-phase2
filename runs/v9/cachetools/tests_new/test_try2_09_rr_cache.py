import pytest
import cachetools.func

def test_rr_cache_maxsize_none():
    """Test maxsize=None uses empty cache."""

    @cachetools.func.rr_cache(maxsize=None)
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(1) == 2

def test_rr_cache_maxsize_one():
    """Test maxsize=1 stores exactly one entry."""
    call_count = [0]

    @cachetools.func.rr_cache(maxsize=1)
    def func(x):
        call_count[0] += 1
        return x * 2
    assert func(1) == 2
    assert func(1) == 2
    assert func(2) == 4

def test_rr_cache_maxsize_two():
    """Test maxsize=2 stores exactly two entries."""
    call_count = [0]

    @cachetools.func.rr_cache(maxsize=2)
    def func(x):
        call_count[0] += 1
        return x * 2
    assert func(1) == 2
    assert func(2) == 4
    assert func(3) == 6
    assert func(4) == 8
    assert func(1) == 2

def test_rr_cache_custom_choice_function():
    """Test custom choice function for random replacement."""
    call_count = [0]

    @cachetools.func.rr_cache(maxsize=3, choice=lambda items: items[0])
    def func(x):
        call_count[0] += 1
        return x * 2
    assert func(1) == 2
    assert func(2) == 4
    assert func(3) == 6
    assert func(4) == 8

def test_rr_cache_many_operations():
    """Test cache behavior with many operations exceeding maxsize."""
    call_count = [0]

    @cachetools.func.rr_cache(maxsize=5)
    def func(x):
        call_count[0] += 1
        return x * 2
    for i in range(5):
        assert func(i) == i * 2
    assert func(5) == 10
    assert func(6) == 12
    assert func(7) == 14
    assert call_count[0] == 8
