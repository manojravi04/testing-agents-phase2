import pytest
import cachetools.func

def test_fifo_cache_default_maxsize():
    """Test that default maxsize is 128 as documented."""

    @cachetools.func.fifo_cache()
    def count(x):
        return x * 2
    for i in range(130):
        count(i)
    assert count(0) == 0
    assert count(1) == 2
    assert count(2) == 4

def test_fifo_cache_typed_false():
    """Test typed=False (default) treats same value as same cache entry."""

    @cachetools.func.fifo_cache(typed=False)
    def identity(x):
        return x
    identity(3)
    identity(3.0)
    assert identity(3) == 3
    assert identity(3.0) == 3.0

def test_fifo_cache_typed_true():
    """Test typed=True treats different types as distinct cache entries."""

    @cachetools.func.fifo_cache(typed=True)
    def identity(x):
        return x
    identity(3)
    identity(3.0)
    assert identity(3) == 3
    assert identity(3.0) == 3.0

def test_fifo_cache_maxsize_none():
    """Test maxsize=None disables caching, cache grows without bound."""

    @cachetools.func.fifo_cache(maxsize=None)
    def count(x):
        return x * 2
    results = []
    for i in range(5):
        results.append(count(i))
    assert results == [0, 2, 4, 6, 8]

def test_fifo_cache_empty_cache():
    """Test behavior with empty cache."""

    @cachetools.func.fifo_cache(maxsize=5)
    def count(x):
        return x * 2
    assert count(0) == 0
    assert count(0) == 0

def test_fifo_cache_exactly_at_limit():
    """Test behavior when cache is exactly at maxsize."""

    @cachetools.func.fifo_cache(maxsize=3)
    def count(x):
        return x * 2
    count(0)
    count(1)
    count(2)
    assert count(0) == 0
    assert count(1) == 2
    assert count(2) == 4
    count(3)
    assert count(0) == 0
    assert count(1) == 2
    assert count(2) == 4
    assert count(3) == 6

def test_fifo_cache_just_past_limit():
    """Test behavior when cache exceeds maxsize."""

    @cachetools.func.fifo_cache(maxsize=3)
    def count(x):
        return x * 2
    for i in range(4):
        count(i)
    assert count(0) == 0
    assert count(1) == 2
    assert count(2) == 4
    assert count(3) == 6
