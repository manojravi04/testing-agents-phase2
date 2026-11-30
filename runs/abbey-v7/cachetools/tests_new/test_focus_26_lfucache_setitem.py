import pytest
from cachetools import LFUCache


def test_lfu_setitem_basic():
    """Test basic setitem operation updates counter."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    assert 1 in cache
    assert cache[1] == 10


def test_lfu_setitem_evicts_least_frequent():
    """Test that setitem with eviction removes least frequent item."""
    cache = LFUCache(maxsize=2)
    cache[1] = 1  # First item, counter should be updated
    cache[2] = 2  # Second item, cache is now full
    
    # Access item 1 to increase its frequency
    _ = cache[1]
    
    # Now add item 3 - should evict item 2 (less frequent than 1)
    cache[3] = 3
    
    assert 1 in cache
    assert 2 not in cache
    assert 3 in cache


def test_lfu_setitem_multiple_items_same_frequency():
    """Test setitem when all items have same frequency."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    
    # All items should be in cache
    assert len(cache) == 3
    assert 1 in cache
    assert 2 in cache
    assert 3 in cache
    
    # Add 4th item - should evict one of the least frequent
    # (all have same frequency, so any one could be evicted)
    cache[4] = 4
    
    assert len(cache) == 3
    assert 4 in cache


def test_lfu_setitem_with_getsizeof():
    """Test setitem works with getsizeof parameter."""
    cache = LFUCache(maxsize=2, getsizeof=lambda x: x)
    cache[1] = 100
    cache[2] = 200
    
    assert len(cache) == 2
    assert cache[1] == 100
    assert cache[2] == 200


def test_lfu_setitem_empty_cache():
    """Test setitem on empty cache."""
    cache = LFUCache(maxsize=2)
    cache[1] = 1
    
    assert len(cache) == 1
    assert cache[1] == 1


def test_lfu_setitem_single_item_cache():
    """Test setitem when cache has exactly one item."""
    cache = LFUCache(maxsize=1)
    cache[1] = 1
    
    assert len(cache) == 1
    assert cache[1] == 1
    
    # Add another item - should evict the existing one
    cache[2] = 2
    
    assert len(cache) == 1
    assert 1 not in cache
    assert 2 in cache


def test_lfu_setitem_update_existing_key():
    """Test setitem updates value and counter for existing key."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    
    # Update the same key with new value
    cache[1] = 20
    
    assert cache[1] == 20
    assert 1 in cache


def test_lfu_setitem_cache_growth():
    """Test setitem operations that grow the cache to maxsize."""
    cache = LFUCache(maxsize=3)
    
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    
    assert len(cache) == 3
    
    # Add 4th item - should evict least frequent
    cache[4] = 4
    
    assert len(cache) == 3
    assert 4 in cache