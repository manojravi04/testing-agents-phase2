import pytest
import cachetools

def test_delitem_with_custom_getsizeof():
    """Test that delitem respects custom getsizeof function."""

    def getsizeof(x):
        return 5
    cache = cachetools.Cache(maxsize=10, getsizeof=getsizeof)
    cache[1] = 'hello'
    assert cache.currsize == 5, 'currsize should be 5 with custom getsizeof'
    del cache[1]
    assert cache.currsize == 0, 'currsize should be 0 after deleting item'

def test_delitem_from_empty_cache_raises_keyerror():
    """Test that deleting from empty cache raises KeyError."""
    cache = cachetools.Cache(maxsize=10)
    with pytest.raises(KeyError):
        del cache[1]

def test_delitem_preserves_other_items():
    """Test that deleting one item doesn't affect others."""
    cache = cachetools.Cache(maxsize=10)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    assert len(cache) == 3, 'cache should have three items'
    del cache[2]
    assert 1 in cache, 'item 1 should still be in cache'
    assert 3 in cache, 'item 3 should still be in cache'
    assert 2 not in cache, 'item 2 should be removed'
    assert len(cache) == 2, 'cache should have two items'
