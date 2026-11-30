import pytest
from cachetools import LFUCache

def test_popitem_returns_lfu_item():
    """Test that popitem returns the least frequently used item."""
    cache = LFUCache(maxsize=3)
    cache[1] = 'a'
    cache[2] = 'b'
    cache[1] = None
    cache[3] = 'c'
    key, value = cache.popitem()
    assert key in (2, 3)
    assert value == 'c' if key == 3 else 'b'

def test_popitem_on_empty_cache_raises_keyerror():
    """Test that popitem on empty cache raises KeyError."""
    cache = LFUCache(maxsize=3)
    with pytest.raises(KeyError):
        cache.popitem()

def test_popitem_preserves_remaining_items():
    """Test that popitem preserves other items in cache."""
    cache = LFUCache(maxsize=5)
    cache[1] = 'one'
    cache[2] = 'two'
    cache[3] = 'three'
    key, value = cache.popitem()
    assert value in ('one', 'two', 'three')
    remaining = list(cache.keys())
    assert len(remaining) == 2
    assert key not in remaining

def test_popitem_with_high_frequency_item():
    """Test that high frequency items are not popped first."""
    cache = LFUCache(maxsize=3)
    cache[1] = 'a'
    cache[2] = 'b'
    cache[1] = None
    cache[1] = None
    cache[3] = 'c'
    key, value = cache.popitem()
    assert key in (2, 3)
    assert key != 1
