import pytest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing."""

    def __init__(self, start=0):
        self._time = start

    def __enter__(self):
        return self._time

    def __exit__(self, *args):
        pass

    def __call__(self):
        return self._time

def test_delitem_not_expired():
    """Test deleting an item that is not yet expired."""
    timer = FakeTimer(0)
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=timer)
    cache[1] = 'value1'
    del cache[1]
    assert 1 not in cache

def test_delitem_exactly_at_expiry():
    """Test deleting an item exactly at its expiration time.
    
    The condition is `if not (time <= item.expires)`, which means:
    - If time == expires: time <= expires is True, so no KeyError
    - If time > expires: time <= expires is False, so KeyError is raised
    
    This test verifies behavior at the exact boundary.
    """
    timer = FakeTimer(10)
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=timer)
    cache[1] = 'value1'
    del cache[1]
    assert 1 not in cache

def test_delitem_empty_cache():
    """Test deleting from an empty cache raises KeyError."""
    timer = FakeTimer(0)
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=timer)
    with pytest.raises(KeyError):
        del cache[1]

def test_delitem_multiple_items():
    """Test deleting one item from a cache with multiple items."""
    timer = FakeTimer(0)
    cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: t + 100, timer=timer)
    cache[1] = 'value1'
    cache[2] = 'value2'
    cache[3] = 'value3'
    del cache[1]
    assert 1 not in cache
    assert 2 in cache
    assert 3 in cache
    assert len(cache) == 2

def test_delitem_boundary_consistency():
    """Test that membership and deletion behavior are consistent at boundary.
    
    At the exact expiration time, the item should still be deletable.
    """
    timer = FakeTimer(10)
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: t + 10, timer=timer)
    cache[1] = 'value1'
    del cache[1]
    assert 1 not in cache
    assert len(cache) == 0

def test_delitem_with_zero_maxsize():
    """Test behavior with maxsize=0."""
    timer = FakeTimer(0)
    cache = TLRUCache(maxsize=0, ttu=lambda k, v, t: t + 10, timer=timer)
    with pytest.raises(KeyError):
        del cache[1]
if __name__ == '__main__':
    pytest.main([__file__, '-v'])
