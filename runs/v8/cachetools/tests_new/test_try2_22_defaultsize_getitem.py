"""Tests for _DefaultSize.__getitem__ via public cache API."""
from cachetools import LRUCache

def test_lru_cache_default_size_one_item():
    """Test cache with default size behavior for single item."""
    cache = LRUCache(maxsize=1)
    cache['x'] = 10
    assert cache['x'] == 10
    assert len(cache) == 1

def test_lru_cache_default_size_two_items():
    """Test cache with default size behavior for two items."""
    cache = LRUCache(maxsize=2)
    cache['a'] = 1
    cache['b'] = 2
    assert cache['a'] == 1
    assert cache['b'] == 2
    assert len(cache) == 2

def test_lru_cache_default_size_large_maxsize():
    """Test cache with large maxsize."""
    cache = LRUCache(maxsize=100)
    for i in range(50):
        cache[f'item{i}'] = i
    assert len(cache) == 50
    for i in range(50):
        assert cache[f'item{i}'] == i
