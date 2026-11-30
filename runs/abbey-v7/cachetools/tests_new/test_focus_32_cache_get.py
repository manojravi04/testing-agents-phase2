import pytest
import cachetools


def test_get_returns_value_when_key_exists():
    """Test that get returns the cached value when key exists."""
    cache = cachetools.Cache(maxsize=10)
    cache["foo"] = 42
    result = cache.get("foo")
    assert result == 42


def test_get_returns_default_when_key_missing():
    """Test that get returns default when key is not in cache."""
    cache = cachetools.Cache(maxsize=10)
    result = cache.get("missing_key")
    assert result is None


def test_get_returns_custom_default_when_key_missing():
    """Test that get returns custom default when key is not in cache."""
    cache = cachetools.Cache(maxsize=10)
    result = cache.get("missing_key", "my_default")
    assert result == "my_default"


def test_get_with_empty_cache():
    """Test get behavior with an empty cache."""
    cache = cachetools.Cache(maxsize=10)
    assert cache.get("anything") is None
    assert cache.get("anything", 100) == 100
    assert list(cache) == []


def test_get_with_cache_at_maxsize():
    """Test get when cache is full but key exists."""
    cache = cachetools.Cache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    assert cache.get(1) == 1
    assert cache.get(2) == 2
    assert cache.get(3) == 3
    assert cache.currsize == 3


def test_get_after_eviction():
    """Test get after items have been evicted due to maxsize."""
    cache = cachetools.Cache(maxsize=2)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3  # Should evict item 1
    assert cache.get(2) == 2
    assert cache.get(3) == 3
    assert cache.get(1) is None


def test_get_with_zero_maxsize():
    """Test get behavior with maxsize=0 (no items allowed)."""
    cache = cachetools.Cache(maxsize=0)
    assert cache.get("key") is None
    assert cache.get("key", "default") == "default"
    assert len(cache) == 0


def test_get_state_after_operations():
    """Test that get doesn't modify cache state."""
    cache = cachetools.Cache(maxsize=10)
    cache["a"] = 1
    cache["b"] = 2
    cache.get("a")
    cache.get("b")
    cache.get("missing", "x")
    assert list(cache) == ["a", "b"]
    assert cache.currsize == 2
    assert cache.get("a") == 1
    assert cache.get("b") == 2