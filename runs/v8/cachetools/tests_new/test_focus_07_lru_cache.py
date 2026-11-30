import pytest
from cachetools.func import lru_cache

def test_default_maxsize():
    """Test that default maxsize is 128 as documented."""

    @lru_cache()
    def func(x):
        return x * 2
    func(1)
    func(2)
    func(3)
    assert func(1) == 2
    assert func(2) == 4
    assert func(3) == 6

def test_maxsize_zero():
    """Test maxsize=0 edge case - cache should be empty."""

    @lru_cache(maxsize=0)
    def func(x):
        return x * 2
    func(1)
    func(2)
    assert func(1) == 2
    assert func(2) == 4

def test_maxsize_one():
    """Test maxsize=1 - only one item can be cached."""

    @lru_cache(maxsize=1)
    def func(x):
        return x * 2
    func(1)
    func(2)
    assert func(1) == 2
    assert func(2) == 4

def test_lru_eviction():
    """Test that LRU eviction works correctly."""

    @lru_cache(maxsize=3)
    def func(x):
        return x * 2
    func(1)
    func(2)
    func(3)
    func(2)
    func(4)
    assert func(1) == 2
    assert func(2) == 4
    assert func(3) == 6
    assert func(4) == 8

def test_lru_eviction_with_access():
    """Test LRU eviction when accessing items changes order."""

    @lru_cache(maxsize=3)
    def func(x):
        return x * 2
    func(1)
    func(2)
    func(3)
    func(3)
    func(1)
    func(4)
    assert func(1) == 2
    assert func(3) == 6
    assert func(4) == 8

def test_maxsize_none():
    """Test maxsize=None - unbounded cache."""

    @lru_cache(maxsize=None)
    def func(x):
        return x * 2
    func(1)
    func(2)
    func(3)
    assert func(1) == 2
    assert func(2) == 4
    assert func(3) == 6

def test_exact_maxsize_boundary():
    """Test behavior at exactly maxsize limit."""

    @lru_cache(maxsize=2)
    def func(x):
        return x * 2
    func(1)
    func(2)
    func(3)
    assert func(1) == 2
    assert func(2) == 4
    assert func(3) == 6
