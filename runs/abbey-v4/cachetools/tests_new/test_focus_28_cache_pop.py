import pytest
import cachetools


def test_pop_existing_key_removes_it():
    """Test that pop removes the key from cache when key exists."""
    cache = cachetools.Cache(maxsize=10)
    cache["a"] = 1
    result = cache.pop("a")
    assert result == 1
    assert "a" not in cache


def test_pop_nonexistent_key_no_default_raises():
    """Test that pop raises KeyError when key doesn't exist and no default."""
    cache = cachetools.Cache(maxsize=10)
    with pytest.raises(KeyError):
        cache.pop("nonexistent")


def test_pop_nonexistent_key_with_default():
    """Test that pop returns default when key doesn't exist."""
    cache = cachetools.Cache(maxsize=10)
    result = cache.pop("nonexistent", "default_value")
    assert result == "default_value"


def test_pop_empty_cache_with_default():
    """Test pop on empty cache with default value."""
    cache = cachetools.Cache(maxsize=10)
    result = cache.pop("key", 42)
    assert result == 42
    assert len(cache) == 0


def test_pop_existing_key_returns_value():
    """Test that pop returns the correct value for existing key."""
    cache = cachetools.Cache(maxsize=10)
    cache["x"] = 100
    result = cache.pop("x")
    assert result == 100


def test_pop_default_is_integer():
    """Test pop with integer default value."""
    cache = cachetools.Cache(maxsize=10)
    result = cache.pop("missing", 0)
    assert result == 0


def test_pop_default_is_none():
    """Test pop with None as default value."""
    cache = cachetools.Cache(maxsize=10)
    result = cache.pop("missing", None)
    assert result is None


def test_pop_multiple_operations_state():
    """Test cache state after multiple pop operations."""
    cache = cachetools.Cache(maxsize=10)
    cache["a"] = 1
    cache["b"] = 2
    cache["c"] = 3
    
    # Pop existing key
    assert cache.pop("a") == 1
    assert "a" not in cache
    assert len(cache) == 2
    
    # Pop non-existing with default
    result = cache.pop("d", 99)
    assert result == 99
    assert len(cache) == 2
    
    # Pop another existing
    assert cache.pop("b") == 2
    assert len(cache) == 1