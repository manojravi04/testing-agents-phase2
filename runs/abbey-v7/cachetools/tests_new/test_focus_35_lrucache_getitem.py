import pytest
from cachetools import LRUCache

def test_getitem_existing_key():
    """Test that getting an existing key returns the value and updates LRU order."""
    cache = LRUCache(maxsize=3)
    cache['a'] = 1
    value = cache['a']
    assert value == 1
    assert list(cache) == ['a']

def test_getitem_missing_key_raises():
    """Test that getting a missing key raises KeyError."""
    cache = LRUCache(maxsize=3)
    with pytest.raises(KeyError):
        cache['missing']

def test_getitem_updates_lru_order():
    """Test that getting a key updates its position in LRU order."""
    cache = LRUCache(maxsize=3)
    cache['a'] = 1
    cache['b'] = 2
    cache['c'] = 3
    cache['a']
    assert list(cache) == ['a', 'b', 'c']

def test_getitem_after_clear():
    """Test that after cache.clear(), getitem raises KeyError for old keys."""
    cache = LRUCache(maxsize=3)
    cache['a'] = 1
    cache.clear()
    with pytest.raises(KeyError):
        cache['a']

def test_getitem_empty_cache():
    """Test that getitem on empty cache raises KeyError."""
    cache = LRUCache(maxsize=3)
    with pytest.raises(KeyError):
        cache['anything']

def test_getitem_maxsize_boundary():
    """Test getitem behavior when cache is at maxsize."""
    cache = LRUCache(maxsize=2)
    cache['a'] = 1
    cache['b'] = 2
    assert cache['a'] == 1
    assert cache['b'] == 2
    cache['a']
    assert list(cache) == ['a', 'b']

def test_getitem_multiple_accesses():
    """Test that multiple getitem calls properly maintain LRU order."""
    cache = LRUCache(maxsize=5)
    cache['a'] = 1
    cache['b'] = 2
    cache['c'] = 3
    cache['d'] = 4
    cache['e'] = 5
    cache['c']
    assert list(cache) == ['a', 'b', 'c', 'd', 'e']
    cache['b']
    assert list(cache) == ['a', 'b', 'c', 'd', 'e']

def test_getitem_preserves_value():
    """Test that getitem returns the correct cached value."""
    cache = LRUCache(maxsize=3)
    cache['x'] = 42
    value = cache['x']
    assert value == 42
    assert cache['x'] == 42

def test_getitem_lru_eviction():
    """Test that LRU eviction works correctly after getitem."""
    cache = LRUCache(maxsize=2)
    cache['a'] = 1
    cache['b'] = 2
    cache['a']
    cache['c'] = 3
    assert cache['b'] == 2
    assert cache['c'] == 3
    with pytest.raises(KeyError):
        cache['a']
    assert list(cache) == ['b', 'c']
