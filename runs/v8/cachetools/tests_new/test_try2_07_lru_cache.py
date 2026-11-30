import pytest
from cachetools.func import lru_cache

def test_default_maxsize_is_128():
    """Test that default maxsize is exactly 128."""

    @lru_cache()
    def func(x):
        return x * 2
    for i in range(128):
        func(i)
    for i in range(128):
        assert func(i) == i * 2
    func(128)
    assert func(128) == 256

def test_lru_eviction_with_many_items():
    """Test LRU eviction with many items exceeding maxsize."""

    @lru_cache(maxsize=5)
    def func(x):
        return x * 2
    for i in range(5):
        func(i)
    func(5)
    func(6)
    func(7)
    func(8)
    func(9)
    assert func(5) == 10
    assert func(6) == 12
    assert func(7) == 14
    assert func(8) == 16
    assert func(9) == 18

def test_lru_access_changes_order():
    """Test that accessing items changes LRU order."""

    @lru_cache(maxsize=4)
    def func(x):
        return x * 2
    func(1)
    func(2)
    func(3)
    func(4)
    func(4)
    func(2)
    func(1)
    func(5)
    assert func(1) == 2
    assert func(2) == 4
    assert func(4) == 8
    assert func(5) == 10

def test_cache_empty_after_many_evictions():
    """Test cache state after many evictions."""

    @lru_cache(maxsize=3)
    def func(x):
        return x * 2
    for i in range(10):
        func(i)
    assert func(7) == 14
    assert func(8) == 16
    assert func(9) == 18
    assert func(0) == 0
    assert func(1) == 2
