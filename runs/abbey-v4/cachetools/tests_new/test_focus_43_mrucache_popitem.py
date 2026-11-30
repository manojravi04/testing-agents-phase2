import pytest
import warnings
from cachetools import MRUCache


def test_popitem__empty_cache():
    """Test that popitem raises KeyError on empty cache."""
    cache = MRUCache(maxsize=2)
    with pytest.raises(KeyError, match="MRUCache is empty"):
        cache.popitem()


def test_popitem__returns_mru():
    """Test that popitem returns the most recently used item."""
    cache = MRUCache(maxsize=3)
    cache[1] = "one"
    cache[2] = "two"
    cache[3] = "three"
    
    # Most recently used should be 3 (last added)
    key, value = cache.popitem()
    assert key == 3
    assert value == "three"
    assert 3 not in cache


def test_popitem__single_item():
    """Test popitem with a single item in cache."""
    cache = MRUCache(maxsize=1)
    cache[1] = "one"
    key, value = cache.popitem()
    assert key == 1
    assert value == "one"
    assert len(cache) == 0


def test_popitem__multiple_items():
    """Test popitem with multiple items."""
    cache = MRUCache(maxsize=5)
    cache[1] = "one"
    cache[2] = "two"
    cache[3] = "three"
    cache[4] = "four"
    cache[5] = "five"
    
    # Most recently used should be 5 (last added)
    key, value = cache.popitem()
    assert key == 5
    assert value == "five"
    assert 5 not in cache


def test_popitem__after_access():
    """Test popitem after accessing items."""
    cache = MRUCache(maxsize=3)
    cache[1] = "one"
    cache[2] = "two"
    cache[3] = "three"
    
    # Access item 1 to make it most recently used
    _ = cache[1]
    
    # Popitem should return 1 (now most recently used)
    key, value = cache.popitem()
    assert key == 1
    assert value == "one"
    assert 1 not in cache


def test_popitem__capacity_exact():
    """Test popitem when cache is exactly at capacity."""
    cache = MRUCache(maxsize=2)
    cache[1] = "one"
    cache[2] = "two"
    
    # Cache is full, popitem should still work
    key, value = cache.popitem()
    assert key in (1, 2)
    assert len(cache) == 1


def test_popitem__after_addition():
    """Test popitem after adding new items."""
    cache = MRUCache(maxsize=2)
    cache[1] = "one"
    cache[2] = "two"
    cache[3] = "three"  # Evicts 1
    
    # Most recently used should be 3
    key, value = cache.popitem()
    assert key == 3
    assert value == "three"
    assert 3 not in cache
    assert len(cache) == 2