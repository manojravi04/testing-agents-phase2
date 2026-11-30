"""Tests for Cache base class."""

import pytest
from cachetools import Cache, TTLCache


def test_cache_setitem_too_large():
    """Test that __setitem__ raises ValueError when value is too large."""
    cache = Cache(maxsize=0)
    with pytest.raises(ValueError, match="value too large"):
        cache[1] = "x"


def test_cache_setitem_too_large_with_custom_getsizeof():
    """Test that __setitem__ raises ValueError when value is too large with custom getsizeof."""
    def getsizeof(value):
        return len(str(value)) * 2
    
    cache = Cache(maxsize=5, getsizeof=getsizeof)
    with pytest.raises(ValueError, match="value too large"):
        cache[1] = "12345"


def test_cache_setitem_evicts_on_add():
    """Test that __setitem__ evicts items when adding exceeds maxsize."""
    def getsizeof(value):
        return len(str(value))
    
    cache = Cache(maxsize=10, getsizeof=getsizeof)
    cache[1] = "x"  # size 1, currsize=1
    cache[2] = "y"  # size 1, currsize=2
    # Adding item with size 10 should evict all items (10 + 2 > 10)
    cache[3] = "1234567890"  # size 10
    # Only key 3 should remain
    assert 3 in cache
    assert 1 not in cache
    assert 2 not in cache
    assert len(cache) == 1


def test_cache_setitem_updates_existing():
    """Test that __setitem__ updates size when updating existing item."""
    def getsizeof(value):
        return len(str(value))
    
    cache = Cache(maxsize=10, getsizeof=getsizeof)
    cache[1] = "x"  # size 1, currsize=1
    cache[2] = "y"  # size 1, currsize=2
    # Update key 1 with value of size 2
    cache[1] = "ab"  # size 2, diffsize = 2 - 1 = 1, currsize = 3
    assert cache[1] == "ab"
    assert cache.currsize == 3


def test_cache_setitem_with_custom_getsizeof():
    """Test that __setitem__ uses custom getsizeof function."""
    def getsizeof(value):
        return len(str(value)) * 2
    
    cache = Cache(maxsize=10, getsizeof=getsizeof)
    cache[1] = "x"  # size 2, currsize=2
    cache[2] = "y"  # size 2, currsize=4
    # Adding item with size 10 should evict items (4 + 10 > 10)
    cache[3] = "12345"  # size 10
    # Only key 3 should remain
    assert 3 in cache
    assert 1 not in cache
    assert 2 not in cache
    assert len(cache) == 1


def test_cache_setitem_evicts_on_update():
    """Test that __setitem__ evicts items when updating exceeds maxsize."""
    def getsizeof(value):
        return len(str(value))
    
    cache = Cache(maxsize=10, getsizeof=getsizeof)
    cache[1] = "x"  # size 1, currsize=1
    cache[2] = "y"  # size 1, currsize=2
    # Update key 1 with value of size 10 (evicts items)
    cache[1] = "1234567890"  # size 10, diffsize = 10 - 1 = 9, currsize = 11, evict 1 item
    # Keys 2 and 1 should remain (11 - 1 = 10)
    assert 1 in cache
    assert 2 in cache
    assert len(cache) == 2


def test_cache_get():
    """Test that get returns value or default."""
    cache = Cache(maxsize=10)
    cache[1] = "x"
    assert cache.get(1) == "x"
    assert cache.get(2, "default") == "default"
    assert cache.get(3, None) is None


def test_cache_pop():
    """Test that pop returns value or default."""
    cache = Cache(maxsize=10)
    cache[1] = "x"
    assert cache.pop(1) == "x"
    assert 1 not in cache
    assert cache.pop(2, "default") == "default"
    assert 2 not in cache


def test_cache_setdefault():
    """Test that setdefault sets value if key not in cache."""
    cache = Cache(maxsize=10)
    result = cache.setdefault(1, "x")
    assert result == "x"
    assert cache[1] == "x"
    
    # setdefault should not change value if key exists
    result = cache.setdefault(1, "y")
    assert result == "x"
    assert cache[1] == "x"
    
    # setdefault should return value if key exists
    result = cache.setdefault(2, "y")
    assert result == "y"
    assert cache[2] == "y"


def test_cache_popitem():
    """Test that popitem returns and removes (key, value) pair."""
    cache = Cache(maxsize=10)
    cache[1] = "x"
    cache[2] = "y"
    key, value = cache.popitem()
    assert key in (1, 2)
    assert value in ("x", "y")
    assert key not in cache
    assert len(cache) == 1


def test_cache_clear():
    """Test that clear removes all items."""
    cache = Cache(maxsize=10)
    cache[1] = "x"
    cache[2] = "y"
    cache.clear()
    assert len(cache) == 0
    assert 1 not in cache
    assert 2 not in cache


def test_cache_len():
    """Test that len returns number of items."""
    cache = Cache(maxsize=10)
    assert len(cache) == 0
    cache[1] = "x"
    assert len(cache) == 1
    cache[2] = "y"
    assert len(cache) == 2
    cache.pop(1)
    assert len(cache) == 1
