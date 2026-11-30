import pytest
import warnings
import cachetools.func

def _create_mru_cache(maxsize=None, typed=False):
    """Helper to create an mru_cache decorator and return it."""
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter('always')
        decorator = cachetools.func.mru_cache(maxsize, typed=typed)
        assert len(w) == 1
        assert issubclass(w[0].category, DeprecationWarning)
    return decorator

def test_mru_cache_basic():
    """Test basic MRU caching with default maxsize."""

    @cachetools.func.mru_cache()
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(1) == 2
    assert func(2) == 4

def test_mru_cache_with_maxsize():
    """Test MRU caching with explicit maxsize."""

    @cachetools.func.mru_cache(maxsize=3)
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(2) == 4
    assert func(3) == 6
    assert func(4) == 8

def test_mru_cache_with_maxsize_none():
    """Test MRU caching with maxsize=None (unbounded cache)."""

    @cachetools.func.mru_cache(maxsize=None)
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(2) == 4
    assert func(1) == 2

def test_mru_cache_typed_true():
    """Test MRU caching with typed=True."""

    @cachetools.func.mru_cache(typed=True)
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(1.0) == 2.0

def test_mru_cache_eviction_order():
    """Test that MRU eviction removes oldest entries when cache is full."""

    @cachetools.func.mru_cache(maxsize=2)
    def func(x):
        return x
    func(1)
    func(2)
    func(3)
    func(4)
    assert func(1) == 1
    assert func(2) == 2
    assert func(3) == 3
    assert func(4) == 4
