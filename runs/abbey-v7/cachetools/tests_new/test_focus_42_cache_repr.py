import cachetools

def test_repr_empty_cache():
    """Test repr of an empty cache."""
    c = cachetools.Cache(maxsize=10)
    assert repr(c) == 'Cache({}, maxsize=10, currsize=0)'

def test_repr_cache_with_one_item():
    """Test repr of cache with one item."""
    c = cachetools.Cache(maxsize=10)
    c[1] = 2
    assert repr(c) == 'Cache({1: 2}, maxsize=10, currsize=2)'

def test_repr_cache_with_large_maxsize():
    """Test repr of cache with large maxsize."""
    c = cachetools.Cache(maxsize=1000)
    c[1] = 2
    assert repr(c) == 'Cache({1: 2}, maxsize=1000, currsize=2)'

def test_repr_cache_with_zero_maxsize():
    """Test repr of cache with zero maxsize."""
    c = cachetools.Cache(maxsize=0)
    assert repr(c) == 'Cache({}, maxsize=0, currsize=0)'
