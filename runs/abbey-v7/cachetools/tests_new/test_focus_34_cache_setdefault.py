import pytest
import cachetools


def test_setdefault_key_exists_returns_existing_value():
    """Test that setdefault returns existing value when key is present."""
    cache = cachetools.Cache(maxsize=10)
    cache['a'] = 100
    result = cache.setdefault('a', 999)
    assert result == 100
    assert cache['a'] == 100


def test_setdefault_key_missing_sets_and_returns_default():
    """Test that setdefault adds missing key with default value."""
    cache = cachetools.Cache(maxsize=10)
    result = cache.setdefault('b', 42)
    assert result == 42
    assert cache['b'] == 42


def test_setdefault_default_none():
    """Test that setdefault with default=None sets None and returns None."""
    cache = cachetools.Cache(maxsize=10)
    result = cache.setdefault('c')
    assert result is None
    assert cache['c'] is None


def test_setdefault_custom_default_string():
    """Test that setdefault with custom string default works."""
    cache = cachetools.Cache(maxsize=10)
    result = cache.setdefault('d', 'hello world')
    assert result == 'hello world'
    assert cache['d'] == 'hello world'


def test_setdefault_empty_cache():
    """Test that setdefault works on empty cache."""
    cache = cachetools.Cache(maxsize=10)
    result = cache.setdefault('e', 100)
    assert result == 100
    assert 'e' in cache
    assert cache['e'] == 100


def test_setdefault_multiple_operations_state():
    """Test that cache state is correct after multiple setdefault calls."""
    cache = cachetools.Cache(maxsize=10)
    cache.setdefault('x', 1)
    cache.setdefault('y', 2)
    cache.setdefault('x', 999)  # key exists, should return 1
    assert len(cache) == 2
    assert cache['x'] == 1
    assert cache['y'] == 2


def test_setdefault_lru_cache():
    """Test that setdefault works with LRU cache."""
    cache = cachetools.LRUCache(maxsize=3)
    cache.setdefault('a', 1)
    cache.setdefault('b', 2)
    assert 'a' in cache
    assert 'b' in cache
    assert cache['a'] == 1
    assert cache['b'] == 2


def test_setdefault_ttl_cache():
    """Test that setdefault works with TTL cache."""
    cache = cachetools.TTLCache(maxsize=10, ttl=100)
    result = cache.setdefault('ttl_key', 'ttl_value')
    assert result == 'ttl_value'
    assert cache['ttl_key'] == 'ttl_value'