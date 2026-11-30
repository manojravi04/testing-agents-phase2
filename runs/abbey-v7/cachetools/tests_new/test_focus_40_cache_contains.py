import pytest
import cachetools


def test_contains_empty_cache():
    """Test __contains__ with an empty cache returns False for any key."""
    cache = cachetools.Cache(maxsize=10)
    assert 1 not in cache
    assert "key" not in cache
    assert None not in cache


def test_contains_existing_key():
    """Test __contains__ returns True for an existing key."""
    cache = cachetools.Cache(maxsize=10)
    cache["foo"] = 1
    assert "foo" in cache


def test_contains_missing_key():
    """Test __contains__ returns False for a missing key."""
    cache = cachetools.Cache(maxsize=10)
    cache["foo"] = 1
    assert "bar" not in cache


def test_contains_after_delete():
    """Test __contains__ returns False after deleting a key."""
    cache = cachetools.Cache(maxsize=10)
    cache["foo"] = 1
    del cache["foo"]
    assert "foo" not in cache


def test_contains_at_maxsize():
    """Test __contains__ works when cache is at maxsize."""
    cache = cachetools.Cache(maxsize=5)
    for i in range(5):
        cache[f"key_{i}"] = i
    assert "key_0" in cache
    assert "key_4" in cache
    assert "key_5" not in cache


def test_contains_lru_eviction():
    """Test __contains__ after LRU eviction removes old keys."""
    cache = cachetools.Cache(maxsize=3)
    cache["a"] = 1
    cache["b"] = 2
    cache["c"] = 3
    assert "a" in cache
    assert "b" in cache
    assert "c" in cache
    
    # Add new key to trigger eviction
    cache["d"] = 4
    # With LRU, 'a' should be evicted
    assert "d" in cache
    # 'a' should no longer be in cache after eviction
    assert "a" not in cache


def test_contains_various_types():
    """Test __contains__ with various key types."""
    cache = cachetools.Cache(maxsize=10)
    cache[0] = 0
    cache[1.5] = 1
    cache["string"] = 2
    cache[None] = 3
    cache[()] = 4
    cache[("tuple",)] = 5
    
    assert 0 in cache
    assert 1.5 in cache
    assert "string" in cache
    assert None in cache
    assert () in cache
    assert ("tuple",) in cache


def test_contains_after_popitem():
    """Test __contains__ returns False after item is popped."""
    cache = cachetools.Cache(maxsize=10)
    cache["foo"] = 1
    cache.popitem()
    assert "foo" not in cache