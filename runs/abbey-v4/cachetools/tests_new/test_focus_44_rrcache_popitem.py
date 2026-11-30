import pytest
import random
from cachetools import RRCache


def test_popitem_empty_cache():
    """Test that popitem on empty cache raises KeyError."""
    cache = RRCache(maxsize=2)
    with pytest.raises(KeyError, match="RRCache is empty"):
        cache.popitem()


def test_popitem_single_item():
    """Test popitem with exactly one item in cache."""
    cache = RRCache(maxsize=2)
    cache["key"] = "value"
    assert len(cache) == 1
    key, value = cache.popitem()
    assert key == "key"
    assert value == "value"
    assert len(cache) == 0


def test_popitem_multiple_items():
    """Test popitem returns a random item from multiple items."""
    cache = RRCache(maxsize=5)
    cache["a"] = 1
    cache["b"] = 2
    cache["c"] = 3
    assert len(cache) == 3
    key, value = cache.popitem()
    assert key in ("a", "b", "c")
    assert value in (1, 2, 3)
    assert key not in cache
    assert len(cache) == 2


def test_popitem_preserves_other_items():
    """Test popitem removes only the selected item, preserves others."""
    cache = RRCache(maxsize=3)
    cache["x"] = 10
    cache["y"] = 20
    cache["z"] = 30
    key, value = cache.popitem()
    # After popitem, exactly one item should be removed
    assert len(cache) == 2
    # The popped key should not be in cache
    assert key not in cache
    # The other two keys should still be in cache
    remaining = list(cache.keys())
    assert len(remaining) == 2


def test_popitem_with_custom_choice_function():
    """Test popitem with custom choice function that selects first item."""
    cache = RRCache(maxsize=2, choice=lambda lst: lst[0])
    cache["first"] = 1
    cache["second"] = 2
    # With custom choice that always picks first, should return first
    key, value = cache.popitem()
    assert key == "first"
    assert value == 1
    assert len(cache) == 1


def test_popitem_cache_size_decreases():
    """Test cache size decreases after each popitem call."""
    cache = RRCache(maxsize=5)
    cache["a"] = 1
    cache["b"] = 2
    cache["c"] = 3
    assert len(cache) == 3
    # Pop one item
    cache.popitem()
    assert len(cache) == 2
    # Pop another item
    cache.popitem()
    assert len(cache) == 1
    # Pop last item
    cache.popitem()
    assert len(cache) == 0


def test_popitem_maxsize_one():
    """Test popitem with maxsize=1."""
    cache = RRCache(maxsize=1)
    cache["only"] = "value"
    assert len(cache) == 1
    key, value = cache.popitem()
    assert key == "only"
    assert value == "value"
    assert len(cache) == 0


def test_popitem_maxsize_zero():
    """Test popitem with maxsize=0 creates empty cache."""
    cache = RRCache(maxsize=0)
    # Cache should be empty immediately
    assert len(cache) == 0
    # popitem should raise KeyError
    with pytest.raises(KeyError, match="RRCache is empty"):
        cache.popitem()


def test_popitem_returns_tuple():
    """Test popitem returns a tuple of (key, value)."""
    cache = RRCache(maxsize=2)
    cache["test"] = 42
    result = cache.popitem()
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert result[0] == "test"
    assert result[1] == 42