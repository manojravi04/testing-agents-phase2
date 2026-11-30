import pytest
from cachetools import FIFOCache


def test_popitem_returns_first_inserted():
    """popitem should return the first inserted key-value pair."""
    cache = FIFOCache(maxsize=5)
    cache[1] = 100
    cache[2] = 200
    cache[3] = 300
    
    # First inserted is (1, 100)
    key, value = cache.popitem()
    assert key == 1
    assert value == 100


def test_popitem_empty_cache_raises_keyerror():
    """popitem should raise KeyError when cache is empty."""
    cache = FIFOCache(maxsize=5)
    with pytest.raises(KeyError):
        cache.popitem()


def test_popitem_single_item():
    """popitem should work with a single item in cache."""
    cache = FIFOCache(maxsize=5)
    cache[1] = 100
    
    key, value = cache.popitem()
    assert key == 1
    assert value == 100
    
    # Cache should be empty after popitem
    assert len(cache) == 0


def test_popitem_multiple_items_fifo_order():
    """popitem should return items in FIFO order."""
    cache = FIFOCache(maxsize=5)
    cache[1] = 100
    cache[2] = 200
    cache[3] = 300
    
    # Should return (1, 100) first (oldest)
    key, value = cache.popitem()
    assert key == 1
    assert value == 100
    
    # Next should be (2, 200)
    key, value = cache.popitem()
    assert key == 2
    assert value == 200
    
    # Last should be (3, 300)
    key, value = cache.popitem()
    assert key == 3
    assert value == 300
    
    # Cache should be empty
    assert len(cache) == 0


def test_popitem_error_message():
    """popitem should raise KeyError with correct message when empty."""
    cache = FIFOCache(maxsize=5)
    with pytest.raises(KeyError) as exc_info:
        cache.popitem()
    assert "FIFOCache" in str(exc_info.value)


def test_popitem_after_eviction():
    """popitem should return correct item after cache eviction."""
    cache = FIFOCache(maxsize=2)
    cache[1] = 100
    cache[2] = 200
    cache[3] = 300  # This should evict item 1
    
    # Item 1 should be evicted, so popitem should return (2, 200)
    key, value = cache.popitem()
    assert key == 2
    assert value == 200
    
    # Item 3 should remain
    assert 3 in cache
    assert cache[3] == 300


def test_popitem_with_maxsize_1():
    """popitem should work correctly with maxsize of 1."""
    cache = FIFOCache(maxsize=1)
    cache[1] = 100
    
    key, value = cache.popitem()
    assert key == 1
    assert value == 100
    
    assert len(cache) == 0