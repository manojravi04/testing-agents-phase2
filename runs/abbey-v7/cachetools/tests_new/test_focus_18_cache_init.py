import pytest
import cachetools

def test_init_maxsize_zero():
    """Test Cache with maxsize=0 - boundary value."""
    cache = cachetools.Cache(maxsize=0)
    assert cache.maxsize == 0
    assert cache.currsize == 0

def test_init_maxsize_one():
    """Test Cache with maxsize=1 - boundary value."""
    cache = cachetools.Cache(maxsize=1)
    assert cache.maxsize == 1
    assert cache.currsize == 0

def test_init_maxsize_two():
    """Test Cache with maxsize=2 - boundary value."""
    cache = cachetools.Cache(maxsize=2)
    assert cache.maxsize == 2
    assert cache.currsize == 0

def test_init_with_getsizeof_none():
    """Test Cache with getsizeof=None (default)."""
    cache = cachetools.Cache(maxsize=10, getsizeof=None)
    assert cache.getsizeof is None
    assert cache.maxsize == 10
    assert cache.currsize == 0

def test_init_with_custom_getsizeof_and_add():
    """Test Cache with custom getsizeof and verify size calculation."""

    def my_getsizeof(obj):
        return len(str(obj))
    cache = cachetools.Cache(maxsize=10, getsizeof=my_getsizeof)
    cache['a'] = 'x'
    assert cache.currsize == 1

def test_init_with_custom_getsizeof_value_two():
    """Test Cache with custom getsizeof that returns value * 2."""

    def my_getsizeof(obj):
        return obj * 2
    cache = cachetools.Cache(maxsize=10, getsizeof=my_getsizeof)
    cache['a'] = 5
    assert cache.currsize == 10
