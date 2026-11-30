import pytest
import cachetools


def test_getsizeof_default_returns_one_for_int():
    """Test that default getsizeof returns 1 for integer value."""
    cache = cachetools.Cache(10)
    assert cache.getsizeof(1) == 1


def test_getsizeof_default_returns_one_for_string():
    """Test that default getsizeof returns 1 for string value."""
    cache = cachetools.Cache(10)
    assert cache.getsizeof("test") == 1


def test_getsizeof_default_returns_one_for_list():
    """Test that default getsizeof returns 1 for list value."""
    cache = cachetools.Cache(10)
    assert cache.getsizeof([]) == 1


def test_getsizeof_default_returns_one_for_none():
    """Test that default getsizeof returns 1 for None value."""
    cache = cachetools.Cache(10)
    assert cache.getsizeof(None) == 1


def test_cache_size_equals_item_count_with_default_getsizeof():
    """Test that cache size equals number of items with default getsizeof."""
    cache = cachetools.Cache(10)
    cache[1] = "a"
    cache[2] = "b"
    cache[3] = "c"
    # With default getsizeof returning 1, cache size should equal item count
    assert cache.currsize == 3
    assert len(cache) == 3


def test_custom_getsizeof_function_is_used():
    """Test that custom getsizeof function is used instead of default."""
    def custom_size(value):
        return len(str(value))
    
    cache = cachetools.Cache(10, getsizeof=custom_size)
    assert cache.getsizeof("test") == 4
    assert cache.getsizeof("hello") == 5


def test_cache_size_with_custom_getsizeof():
    """Test that cache size uses custom getsizeof function."""
    def custom_size(value):
        return len(str(value))
    
    cache = cachetools.Cache(10, getsizeof=custom_size)
    cache["a"] = "x"
    cache["b"] = "y"
    # "x" has length 1, "y" has length 1
    assert cache.currsize == 2
    assert len(cache) == 2


def test_getsizeof_with_empty_cache():
    """Test getsizeof works on cache with no items."""
    cache = cachetools.Cache(10)
    # getsizeof should still work even when cache is empty
    assert cache.getsizeof(123) == 1
    assert cache.getsizeof("test") == 1
    assert cache.currsize == 0