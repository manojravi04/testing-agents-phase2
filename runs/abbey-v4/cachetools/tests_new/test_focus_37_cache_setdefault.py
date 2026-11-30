import pytest
import cachetools

def test_setdefault_existing_key_returns_value():
    """setdefault should return existing value when key is present."""
    cache = cachetools.Cache(maxsize=128)
    cache['a'] = 1
    result = cache.setdefault('a', 999)
    assert result == 1

def test_setdefault_missing_key_sets_and_returns_default():
    """setdefault should set and return default when key is absent."""
    cache = cachetools.Cache(maxsize=128)
    result = cache.setdefault('b', 42)
    assert result == 42
    assert cache['b'] == 42

def test_setdefault_with_none_default():
    """setdefault should handle None as default value."""
    cache = cachetools.Cache(maxsize=128)
    result = cache.setdefault('key', None)
    assert result is None
    assert cache['key'] is None

def test_setdefault_with_zero_default():
    """setdefault should handle 0 as default value."""
    cache = cachetools.Cache(maxsize=128)
    result = cache.setdefault('key', 0)
    assert result == 0
    assert cache['key'] == 0

def test_setdefault_with_false_default():
    """setdefault should handle False as default value."""
    cache = cachetools.Cache(maxsize=128)
    result = cache.setdefault('key', False)
    assert result is False
    assert cache['key'] is False

def test_setdefault_multiple_keys():
    """setdefault should work correctly with multiple keys."""
    cache = cachetools.Cache(maxsize=128)
    cache.setdefault('a', 1)
    cache.setdefault('b', 2)
    cache.setdefault('c', 3)
    assert cache['a'] == 1
    assert cache['b'] == 2
    assert cache['c'] == 3

def test_setdefault_overwrites_existing_does_not_change():
    """setdefault should not change existing value when key is present."""
    cache = cachetools.Cache(maxsize=128)
    cache['a'] = 1
    cache.setdefault('a', 999)
    assert cache['a'] == 1
    assert cache.setdefault('a', 999) == 1

def test_setdefault_cache_at_capacity():
    """setdefault should work when cache is at capacity."""
    cache = cachetools.Cache(maxsize=128)
    for i in range(128):
        cache.setdefault(i, i)
    assert cache.currsize == 128
