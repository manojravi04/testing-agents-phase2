import pytest
import cachetools


def test_cache_init_with_maxsize():
    """Test Cache initialization with explicit maxsize parameter."""
    cache = cachetools.Cache(maxsize=10)
    assert cache.maxsize == 10


def test_cache_init_maxsize_zero():
    """Test Cache initialization with maxsize=0 (boundary value)."""
    cache = cachetools.Cache(maxsize=0)
    assert cache.maxsize == 0
    assert cache.currsize == 0


def test_cache_init_maxsize_one():
    """Test Cache initialization with maxsize=1 (boundary value)."""
    cache = cachetools.Cache(maxsize=1)
    assert cache.maxsize == 1
    assert cache.currsize == 0


def test_cache_init_maxsize_two():
    """Test Cache initialization with maxsize=2 (boundary value)."""
    cache = cachetools.Cache(maxsize=2)
    assert cache.maxsize == 2
    assert cache.currsize == 0


def test_cache_init_with_custom_getsizeof():
    """Test Cache initialization with custom getsizeof function."""
    def custom_size(obj):
        return len(str(obj))
    
    cache = cachetools.Cache(maxsize=10, getsizeof=custom_size)
    assert cache.maxsize == 10
    assert cache.currsize == 0
    assert cache.getsizeof is custom_size


def test_cache_init_without_custom_getsizeof():
    """Test Cache initialization without custom getsizeof (default behavior)."""
    cache = cachetools.Cache(maxsize=10)
    assert cache.maxsize == 10
    assert cache.currsize == 0
    assert cache.getsizeof is cachetools.Cache.getsizeof


def test_cache_init_currsize_initially_zero():
    """Test that currsize is initialized to 0 after Cache creation."""
    cache = cachetools.Cache(maxsize=10)
    # currsize should be 0 right after initialization
    assert cache.currsize == 0


def test_cache_init_getsizeof_assignment():
    """Test that custom getsizeof is assigned and __size dict is created."""
    def custom_size(obj):
        return 1
    
    cache = cachetools.Cache(maxsize=10, getsizeof=custom_size)
    # When custom getsizeof is provided, __size dict should be created
    # This tests line 51 logic indirectly through getsizeof assignment
    assert cache.getsizeof is custom_size
    assert cache.currsize == 0