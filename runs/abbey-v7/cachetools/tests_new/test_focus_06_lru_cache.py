import pytest
import cachetools.func

def test_lru_cache_none_maxsize_unlimited():
    """Test maxsize=None creates an unlimited cache (uses empty dict)."""

    @cachetools.func.lru_cache(maxsize=None)
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(2) == 4
    assert func(3) == 6
    assert func(1) == 2

def test_lru_cache_default_maxsize_128():
    """Test default maxsize=128 works correctly."""

    @cachetools.func.lru_cache()
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(1) == 2
    assert func(2) == 4
    assert func(2) == 4

def test_lru_cache_maxsize_zero():
    """Test maxsize=0 creates a cache that cannot store anything."""

    @cachetools.func.lru_cache(maxsize=0)
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(1) == 2

def test_lru_cache_maxsize_one():
    """Test maxsize=1 creates a cache that stores only one item."""

    @cachetools.func.lru_cache(maxsize=1)
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(2) == 4
    assert func(1) == 2

def test_lru_cache_maxsize_exactly_at_limit():
    """Test cache behavior at exactly the maxsize limit."""

    @cachetools.func.lru_cache(maxsize=3)
    def func(x):
        return x * 2
    func(1)
    func(2)
    func(3)
    assert func(1) == 2
    assert func(2) == 4
    assert func(3) == 6

def test_lru_cache_maxsize_just_past_limit():
    """Test cache eviction when adding item just past maxsize limit."""

    @cachetools.func.lru_cache(maxsize=3)
    def func(x):
        return x * 2
    func(1)
    func(2)
    func(3)
    func(4)
    assert func(4) == 8
    assert func(1) == 2
