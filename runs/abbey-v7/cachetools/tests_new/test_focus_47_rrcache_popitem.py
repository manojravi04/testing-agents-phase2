import pytest
import random
from cachetools import RRCache

def test_popitem_empty_cache():
    """Test that popitem on empty cache raises KeyError with proper message."""
    cache = RRCache(maxsize=5)
    with pytest.raises(KeyError, match='RRCache is empty'):
        cache.popitem()

def test_popitem_returns_tuple():
    """Test that popitem returns a (key, value) tuple."""
    cache = RRCache(maxsize=3)
    cache[1] = 'one'
    cache[2] = 'two'
    key, value = cache.popitem()
    assert isinstance(key, int)
    assert isinstance(value, str)
    assert key in (1, 2)
    assert value in ('one', 'two')
    assert key not in cache

def test_popitem_with_custom_choice():
    """Test popitem with custom choice function that returns first element."""
    cache = RRCache(maxsize=3, choice=lambda x: x[0])
    cache[1] = 10
    cache[2] = 20
    key, value = cache.popitem()
    assert key == 1
    assert value == 10
    assert len(cache) == 1
    assert 2 in cache

def test_popitem_multiple_calls():
    """Test multiple popitem calls reduce cache size correctly."""
    cache = RRCache(maxsize=5)
    for i in range(10):
        cache[i] = i * 10
    for _ in range(3):
        key, value = cache.popitem()
        assert key not in cache
        assert value == key * 10
    assert len(cache) == 7
    assert 0 in cache
    assert 1 in cache
    assert 2 in cache

def test_popitem_maxsize_one():
    """Test popitem with maxsize of 1."""
    cache = RRCache(maxsize=1)
    cache[1] = 100
    key, value = cache.popitem()
    assert key == 1
    assert value == 100
    assert len(cache) == 0
    assert key not in cache

def test_popitem_after_add_replaces():
    """Test that after popitem, new items can be added."""
    cache = RRCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    key, value = cache.popitem()
    assert key not in cache
    assert len(cache) == 1
    cache[3] = 30
    assert len(cache) == 2
    assert 3 in cache

def test_popitem_with_string_keys():
    """Test popitem with string keys and values."""
    cache = RRCache(maxsize=3)
    cache['a'] = 'apple'
    cache['b'] = 'banana'
    key, value = cache.popitem()
    assert isinstance(key, str)
    assert isinstance(value, str)
    assert key in ('a', 'b')
    assert key not in cache
    assert len(cache) == 1
