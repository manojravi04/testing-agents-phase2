import pytest
from cachetools import LRUCache


def test_popitem_empty_cache():
    """Test that popitem on empty cache raises KeyError."""
    cache = LRUCache(maxsize=5)
    with pytest.raises(KeyError, match="LRUCache is empty"):
        cache.popitem()


def test_popitem_returns_lru_item():
    """Test that popitem returns the least recently used item."""
    cache = LRUCache(maxsize=3)
    cache[1] = "first"
    cache[2] = "second"
    cache[3] = "third"
    
    # After adding 1, 2, 3 in order, 1 is least recently used
    key, value = cache.popitem()
    assert key == 1
    assert value == "first"
    assert len(cache) == 2
    assert 2 in cache
    assert 3 in cache


def test_popitem_single_item():
    """Test popitem with exactly one item in cache."""
    cache = LRUCache(maxsize=5)
    cache[42] = "answer"
    
    key, value = cache.popitem()
    assert key == 42
    assert value == "answer"
    assert len(cache) == 0


def test_popitem_multiple_items():
    """Test popitem with multiple items - returns LRU."""
    cache = LRUCache(maxsize=5)
    cache["a"] = 1
    cache["b"] = 2
    cache["c"] = 3
    cache["d"] = 4
    cache["e"] = 5
    
    # "a" should be LRU (first inserted)
    key, value = cache.popitem()
    assert key == "a"
    assert value == 1
    assert len(cache) == 4
    assert "b" in cache
    assert "c" in cache
    assert "d" in cache
    assert "e" in cache


def test_popitem_updates_access_order():
    """Test that popitem removes item and doesn't affect remaining order."""
    cache = LRUCache(maxsize=5)
    cache["x"] = 10
    cache["y"] = 20
    cache["z"] = 30
    
    # Pop the LRU item
    key, value = cache.popitem()
    assert key == "x"
    assert value == 10
    
    # Remaining items should still have their order
    key2, value2 = cache.popitem()
    assert key2 == "y"
    assert value2 == 20
    assert len(cache) == 1
    assert "z" in cache


def test_popitem_with_maxsize_1():
    """Test popitem with maxsize of 1."""
    cache = LRUCache(maxsize=1)
    cache["only"] = "value"
    
    key, value = cache.popitem()
    assert key == "only"
    assert value == "value"
    assert len(cache) == 0


def test_popitem_after_clear():
    """Test popitem on cache after it has been cleared."""
    cache = LRUCache(maxsize=5)
    cache["a"] = 1
    cache.clear()
    
    with pytest.raises(KeyError, match="LRUCache is empty"):
        cache.popitem()


def test_popitem_preserves_remaining_values():
    """Test that popitem returns correct value and removes item."""
    cache = LRUCache(maxsize=3)
    cache["first"] = "one"
    cache["second"] = "two"
    cache["third"] = "three"
    
    # Pop LRU (first)
    key, value = cache.popitem()
    assert key == "first"
    assert value == "one"
    assert "second" in cache
    assert cache["second"] == "two"
    assert "third" in cache
    assert cache["third"] == "three"
    assert len(cache) == 2