"""Tests for _DefaultSize.__getitem__ via public cache API."""
from cachetools import LRUCache

def test_lru_cache_default_size_behavior():
    """Test that cache works with default size behavior."""
    cache = LRUCache(maxsize=5)
    cache['a'] = 1
    assert cache['a'] == 1

def test_lru_cache_multiple_items():
    """Test cache stores multiple items correctly."""
    cache = LRUCache(maxsize=5)
    cache['a'] = 1
    cache['b'] = 2
    cache['c'] = 3
    assert cache['a'] == 1
    assert cache['b'] == 2
    assert cache['c'] == 3

def test_lru_cache_clear_resets_cache():
    """Test cache is empty after clear."""
    cache = LRUCache(maxsize=5)
    cache['a'] = 1
    cache.clear()
    assert len(cache) == 0

def test_lru_cache_update_existing_key():
    """Test updating existing key works correctly."""
    cache = LRUCache(maxsize=5)
    cache['a'] = 1
    cache['a'] = 2
    assert cache['a'] == 2

def test_lru_cache_delete_key():
    """Test deleting a key removes it from cache."""
    cache = LRUCache(maxsize=5)
    cache['a'] = 1
    cache['b'] = 2
    del cache['a']
    assert cache['b'] == 2
    assert 'a' not in cache

def test_lru_cache_with_many_items_at_capacity():
    """Test cache holds exactly maxsize items."""
    cache = LRUCache(maxsize=10)
    for i in range(10):
        cache[f'key{i}'] = i
    assert len(cache) == 10
    for i in range(10):
        assert cache[f'key{i}'] == i
