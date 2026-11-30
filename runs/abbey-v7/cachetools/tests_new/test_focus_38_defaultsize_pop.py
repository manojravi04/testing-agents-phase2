import pytest
import cachetools

def test_defaultsize_pop_with_zero_arg():
    """Test that _DefaultSize.pop works with different argument values."""
    from cachetools import _DefaultSize
    ds = _DefaultSize()
    result = ds.pop(0)
    assert result == 1

def test_defaultsize_pop_with_one_arg():
    """Test that _DefaultSize.pop works with argument 1."""
    from cachetools import _DefaultSize
    ds = _DefaultSize()
    result = ds.pop(1)
    assert result == 1

def test_defaultsize_pop_with_two_arg():
    """Test that _DefaultSize.pop works with argument 2."""
    from cachetools import _DefaultSize
    ds = _DefaultSize()
    result = ds.pop(2)
    assert result == 1

def test_lru_cache_pop_returns_value():
    """Test that LRU cache pop returns the stored value."""
    cache = cachetools.LRUCache(2)
    cache['a'] = 100
    result = cache.pop('a')
    assert result == 100

def test_lru_cache_pop_removes_item():
    """Test that LRU cache pop removes the item from cache."""
    cache = cachetools.LRUCache(3)
    cache['a'] = 1
    cache['b'] = 2
    cache['c'] = 3
    cache.pop('b')
    assert 'b' not in cache
    assert len(cache) == 2

def test_lru_cache_pop_nonexistent_raises_keyerror():
    """Test that LRU cache pop raises KeyError for missing key."""
    cache = cachetools.LRUCache(2)
    with pytest.raises(KeyError):
        cache.pop('missing')

def test_lru_cache_pop_empty_cache_raises_keyerror():
    """Test that LRU cache pop raises KeyError on empty cache."""
    cache = cachetools.LRUCache(2)
    with pytest.raises(KeyError):
        cache.pop('anything')
