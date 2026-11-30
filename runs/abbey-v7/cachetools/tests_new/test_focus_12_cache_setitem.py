import pytest
import cachetools

def test_setitem_exactly_at_limit():
    """Test adding item that fits exactly at maxsize."""
    cache = cachetools.Cache(maxsize=5, getsizeof=lambda x: 1)
    cache['key1'] = 1
    cache['key2'] = 2
    cache['key3'] = 3
    cache['key4'] = 4
    cache['key5'] = 5
    assert len(cache) == 5
    assert cache.currsize == 5

def test_setitem_boundary_zero_size():
    """Test cache with items of zero size (boundary value)."""
    cache = cachetools.Cache(maxsize=5, getsizeof=lambda x: 0)
    cache['key'] = 'value'
    assert len(cache) == 1
    assert cache.currsize == 0
    cache['key2'] = 'value2'
    assert len(cache) == 2
    assert cache.currsize == 0
