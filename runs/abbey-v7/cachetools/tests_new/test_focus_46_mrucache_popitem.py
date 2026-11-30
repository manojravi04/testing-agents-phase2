import pytest
from cachetools import MRUCache

def test_popitem__single_item():
    """Test popitem on cache with single item."""
    cache = MRUCache(maxsize=3)
    cache['a'] = 1
    key, value = cache.popitem()
    assert key == 'a'
    assert value == 1
    assert len(cache) == 0

def test_popitem__maxsize_one():
    """Test popitem on cache with maxsize=1."""
    cache = MRUCache(maxsize=1)
    cache['x'] = 10
    key, value = cache.popitem()
    assert key == 'x'
    assert value == 10
    assert len(cache) == 0

def test_popitem__maxsize_zero():
    """Test popitem on cache with maxsize=0 (empty cache)."""
    cache = MRUCache(maxsize=0)
    with pytest.raises(KeyError):
        cache.popitem()

def test_popitem__maxsize_negative():
    """Test popitem on cache with negative maxsize (empty cache)."""
    cache = MRUCache(maxsize=-1)
    with pytest.raises(KeyError):
        cache.popitem()

def test_popitem__returns_tuple():
    """Test that popitem returns a tuple of (key, value)."""
    cache = MRUCache(maxsize=3)
    cache['key'] = 'value'
    result = cache.popitem()
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert result[0] == 'key'
    assert result[1] == 'value'
