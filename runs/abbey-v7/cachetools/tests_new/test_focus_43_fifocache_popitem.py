import pytest
from cachetools import FIFOCache


def test_popitem_empty_cache():
    """popitem on empty cache raises KeyError."""
    cache = FIFOCache(maxsize=3)
    with pytest.raises(KeyError, match="FIFOCache is empty"):
        cache.popitem()


def test_popitem_single_item():
    """popitem on cache with one item returns that item and empties cache."""
    cache = FIFOCache(maxsize=3)
    cache[1] = 100
    key, value = cache.popitem()
    assert key == 1
    assert value == 100
    assert len(cache) == 0


def test_popitem_fifo_order():
    """popitem returns items in FIFO order (first inserted first)."""
    cache = FIFOCache(maxsize=5)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    key1, value1 = cache.popitem()
    key2, value2 = cache.popitem()
    key3, value3 = cache.popitem()
    assert key1 == 1 and value1 == 1
    assert key2 == 2 and value2 == 2
    assert key3 == 3 and value3 == 3
    assert len(cache) == 0


def test_popitem_with_custom_getsizeof():
    """popitem works correctly with custom getsizeof function."""
    def my_getsizeof(value):
        return len(str(value))
    cache = FIFOCache(maxsize=3, getsizeof=my_getsizeof)
    cache["a"] = "hello"
    cache["b"] = "world"
    key, value = cache.popitem()
    assert key == "a"
    assert value == "hello"
    assert len(cache) == 1


def test_popitem_after_add_then_add_again():
    """popitem removes first inserted even after new items added."""
    cache = FIFOCache(maxsize=2)
    cache[1] = 1
    cache[2] = 2
    key, value = cache.popitem()
    assert key == 1 and value == 1
    # Now add new items
    cache[3] = 3
    cache[4] = 4
    key, value = cache.popitem()
    assert key == 2 and value == 2
    assert len(cache) == 2
    assert 3 in cache
    assert 4 in cache
    assert 1 not in cache
    assert 2 not in cache


def test_popitem_maxsize_zero():
    """popitem on cache with maxsize=0 raises KeyError."""
    cache = FIFOCache(maxsize=0)
    with pytest.raises(KeyError, match="FIFOCache is empty"):
        cache.popitem()


def test_popitem_maxsize_one():
    """popitem on cache with maxsize=1 works correctly."""
    cache = FIFOCache(maxsize=1)
    cache[1] = 10
    key, value = cache.popitem()
    assert key == 1 and value == 10
    assert len(cache) == 0
    with pytest.raises(KeyError, match="FIFOCache is empty"):
        cache.popitem()


def test_popitem_full_cache_then_popitem():
    """popitem removes first inserted from full cache."""
    cache = FIFOCache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    # Cache is full, popitem should remove 1 (first inserted)
    key, value = cache.popitem()
    assert key == 1 and value == 1
    assert len(cache) == 2
    assert 2 in cache
    assert 3 in cache
    assert 1 not in cache