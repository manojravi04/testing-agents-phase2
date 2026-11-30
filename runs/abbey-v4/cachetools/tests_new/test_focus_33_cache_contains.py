import pytest
import cachetools


def test_contains_empty_cache():
    """Test __contains__ with an empty cache."""
    cache = cachetools.Cache(maxsize=10)
    assert "key" not in cache


def test_contains_with_item():
    """Test __contains__ when key exists in cache."""
    cache = cachetools.Cache(maxsize=10)
    cache["key"] = "value"
    assert "key" in cache


def test_contains_with_multiple_items():
    """Test __contains__ with multiple items in cache."""
    cache = cachetools.Cache(maxsize=10)
    cache["key1"] = "value1"
    cache["key2"] = "value2"
    assert "key1" in cache
    assert "key2" in cache
    assert "key3" not in cache


def test_contains_after_removal():
    """Test __contains__ after removing an item."""
    cache = cachetools.Cache(maxsize=10)
    cache["key"] = "value"
    del cache["key"]
    assert "key" not in cache


def test_contains_with_special_keys():
    """Test __contains__ with special characters in keys."""
    cache = cachetools.Cache(maxsize=10)
    cache["key-with-dash"] = "value"
    cache["key.with.dot"] = "value"
    assert "key-with-dash" in cache
    assert "key.with.dot" in cache
    assert "key_with_underscore" not in cache


def test_contains_with_numeric_keys():
    """Test __contains__ with numeric keys."""
    cache = cachetools.Cache(maxsize=10)
    cache[1] = "value1"
    cache[2] = "value2"
    assert 1 in cache
    assert 2 in cache
    assert 3 not in cache


def test_contains_after_eviction():
    """Test __contains__ after cache eviction due to maxsize."""
    cache = cachetools.Cache(maxsize=2)
    cache["key1"] = "value1"
    cache["key2"] = "value2"
    cache["key3"] = "value3"  # Should evict key1
    assert "key2" in cache
    assert "key3" in cache
    assert "key1" not in cache


def test_contains_with_none_key():
    """Test __contains__ with None as key."""
    cache = cachetools.Cache(maxsize=10)
    cache[None] = "value"
    assert None in cache
    assert "other" not in cache