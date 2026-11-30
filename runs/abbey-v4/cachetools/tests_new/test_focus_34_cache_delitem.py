import cachetools

def test_delitem_basic():
    """Test basic deletion from a cache with items."""
    cache = cachetools.Cache(maxsize=10)
    cache[1] = 'value1'
    del cache[1]
    assert 1 not in cache

def test_delitem_updates_currsize():
    """Test that deletion correctly updates current size."""
    cache = cachetools.Cache(maxsize=10, getsizeof=lambda x: 5)
    cache[1] = 'value1'
    assert cache.currsize == 5
    del cache[1]
    assert cache.currsize == 0

def test_delitem_empty_cache():
    """Test deletion from empty cache raises KeyError."""
    cache = cachetools.Cache(maxsize=10)
    try:
        del cache[1]
        assert False, 'Should have raised KeyError'
    except KeyError:
        pass

def test_delitem_last_item():
    """Test deletion of the last item in cache."""
    cache = cachetools.Cache(maxsize=10)
    cache[1] = 'value1'
    assert cache.currsize > 0
    del cache[1]
    assert cache.currsize == 0

def test_delitem_multiple_items():
    """Test deletion from cache with multiple items."""
    cache = cachetools.Cache(maxsize=10, getsizeof=lambda x: 10)
    cache[1] = 'value1'
    cache[2] = 'value2'
    cache[3] = 'value3'
    assert cache.currsize == 30
    del cache[2]
    assert cache.currsize == 20

def test_delitem_with_custom_getsizeof():
    """Test deletion with custom getsizeof function."""

    def custom_size(x):
        return len(str(x))
    cache = cachetools.Cache(maxsize=10, getsizeof=custom_size)
    cache[1] = 'hello'
    assert cache.currsize == 5
    del cache[1]
    assert cache.currsize == 0

def test_delitem_with_getsizeof_zero():
    """Test deletion when item size is zero."""
    cache = cachetools.Cache(maxsize=10, getsizeof=lambda x: 0)
    cache[1] = 'anything'
    assert cache.currsize == 0
    del cache[1]
    assert cache.currsize == 0
