import pytest
from cachetools import Cache










def test_cache_setitem_larger_size():
    """Test that setting larger value works correctly."""
    cache = Cache(maxsize=10)
    cache['a'] = 1  # size 1
    cache['b'] = 2  # size 1
    cache['c'] = 3  # size 1
    # Update 'a' with larger size - total size becomes 5
    cache['a'] = 100  # size 3
    assert cache.currsize == 5
    assert len(cache) == 3


def test_cache_setitem_larger_size_at_maxsize():
    """Test that setting larger value at maxsize evicts items."""
    cache = Cache(maxsize=3)
    cache['a'] = 1  # size 1
    cache['b'] = 2  # size 1
    cache['c'] = 3  # size 1, total 3
    # Update 'a' with larger size - should evict items
    cache['a'] = 100  # size 3
    assert cache.currsize == 3
    assert len(cache) == 2
















