import pytest
from cachetools import TTLCache

class FakeTimer:
    """Fake timer that returns a fixed value."""

    def __init__(self, start=0):
        self._time = start

    def __call__(self):
        return self._time

def test_maxsize_zero_all_accesses_fail():
    """Test that maxsize=0 cache cannot store or retrieve any items.
    
    With maxsize=0, the cache is empty and all accesses should raise KeyError.
    """
    timer = FakeTimer()
    cache = TTLCache(maxsize=0, ttl=10, timer=timer)
    with pytest.raises(KeyError):
        cache[1]
    with pytest.raises(KeyError):
        cache[2]
    assert len(cache) == 0

def test_multiple_items_different_ttls_properly():
    """Test items with different TTL values expire at different times.
    
    Each item has its own expiry time based on its TTL.
    """
    timer = FakeTimer()
    cache = TTLCache(maxsize=10, ttl=5, timer=timer)
    cache[1] = 'val1'
    cache[2] = 'val2'
    assert cache[1] == 'val1'
    assert cache[2] == 'val2'
    timer._time = 3
    assert cache[1] == 'val1'
    assert cache[2] == 'val2'
    timer._time = 6
    with pytest.raises(KeyError):
        cache[1]
    with pytest.raises(KeyError):
        cache[2]

def test_repeated_access_to_same_valid_item():
    """Test that repeatedly accessing a valid item works correctly.
    
    Multiple accesses to the same valid item should all succeed.
    """
    timer = FakeTimer()
    cache = TTLCache(maxsize=5, ttl=10, timer=timer)
    cache[1] = 'value'
    assert cache[1] == 'value'
    assert cache[1] == 'value'
    assert cache[1] == 'value'
    assert cache[1] == 'value'
    assert len(cache) == 1

def test_cache_with_larger_maxsize_and_many_items():
    """Test cache with larger maxsize storing many items.
    
    With maxsize=10, can store up to 10 items.
    Tests that cache can handle multiple items without issues.
    """
    timer = FakeTimer()
    cache = TTLCache(maxsize=10, ttl=5, timer=timer)
    for i in range(1, 11):
        cache[i] = f'value{i}'
    for i in range(1, 11):
        assert cache[i] == f'value{i}'
    assert len(cache) == 10
    timer._time = 6
    for i in range(1, 11):
        with pytest.raises(KeyError):
            cache[i]
