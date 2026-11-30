import cachetools

def test_add_item_when_cache_not_full():
    """Test adding an item when cache has room."""
    cache = cachetools.Cache(maxsize=5)
    cache['a'] = 10
    assert len(cache) == 1
    assert cache['a'] == 10

def test_add_item_updates_existing_key_with_same_size():
    """Test updating an existing key with a value of same size."""
    cache = cachetools.Cache(maxsize=10)
    cache['a'] = 10
    cache['a'] = 20
    assert len(cache) == 1
    assert cache['a'] == 20
    assert cache.currsize == 1

def test_add_item_updates_existing_key_with_larger_size():
    """Test updating an existing key with a larger value."""
    cache = cachetools.Cache(maxsize=10)
    cache['a'] = 10
    cache['a'] = 20
    assert len(cache) == 1
    assert cache['a'] == 20
    assert cache.currsize == 2

def test_add_item_updates_existing_key_with_smaller_size():
    """Test updating an existing key with a smaller value."""
    cache = cachetools.Cache(maxsize=10)
    cache['a'] = 20
    cache['a'] = 10
    assert len(cache) == 1
    assert cache['a'] == 10
    assert cache.currsize == 1

def test_add_item_evicts_when_cache_full():
    """Test that items are evicted when cache is full."""
    cache = cachetools.Cache(maxsize=2)
    cache['a'] = 10
    cache['b'] = 20
    cache['c'] = 30
    assert len(cache) == 2
    assert 'a' not in cache
    assert 'b' in cache
    assert 'c' in cache

def test_add_item_with_custom_getsizeof():
    """Test cache with custom size function."""

    def custom_size(x):
        return len(str(x))
    cache = cachetools.Cache(maxsize=5, getsizeof=custom_size)
    cache['a'] = 123
    cache['b'] = 4567
    assert len(cache) == 2
    assert cache.currsize == 7

def test_add_multiple_items_reaches_maxsize():
    """Test that cache reaches maxsize and evicts correctly."""
    cache = cachetools.Cache(maxsize=3)
    cache['a'] = 1
    cache['b'] = 2
    cache['c'] = 3
    assert len(cache) == 3
    assert cache.currsize == 3
    cache['d'] = 4
    assert len(cache) == 3
    assert 'a' not in cache
    assert 'd' in cache
    assert cache.currsize == 3
