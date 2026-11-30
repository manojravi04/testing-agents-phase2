import pytest
import cachetools

def test_getsizeof_default_returns_one():
    """Default getsizeof returns 1 for any value, as documented."""
    cache = cachetools.Cache(maxsize=10)
    assert cache.getsizeof('anything') == 1

def test_getsizeof_custom_function():
    """Custom getsizeof function is used for size calculation."""

    def custom_size(value):
        return len(str(value))
    cache = cachetools.Cache(maxsize=10, getsizeof=custom_size)
    assert cache.getsizeof('hello') == 5

def test_getsizeof_empty_cache():
    """getsizeof works on empty cache - still returns default size for any value."""
    cache = cachetools.Cache(maxsize=10)
    assert cache.getsizeof('test') == 1

def test_getsizeof_with_none_value():
    """getsizeof works with None value."""
    cache = cachetools.Cache(maxsize=10)
    cache['key'] = None
    assert cache.getsizeof(None) == 1

def test_getsizeof_with_numeric_value():
    """getsizeof works with numeric value."""
    cache = cachetools.Cache(maxsize=10)
    cache['key'] = 42
    assert cache.getsizeof(42) == 1

def test_getsizeof_with_list_value():
    """getsizeof works with list value."""
    cache = cachetools.Cache(maxsize=10)
    cache['key'] = [1, 2, 3]
    assert cache.getsizeof([1, 2, 3]) == 1

def test_currsize_with_default_getsizeof():
    """currsize equals number of items when using default getsizeof."""
    cache = cachetools.Cache(maxsize=10)
    cache['a'] = 1
    cache['b'] = 2
    cache['c'] = 3
    assert cache.currsize == 3
