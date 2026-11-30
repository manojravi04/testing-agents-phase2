import math
import pytest
from cachetools import TTLCache

class CallableTimer:
    """Timer that is both callable and a context manager."""

    def __init__(self, time_value=0):
        self._time = time_value

    def __call__(self):
        return self._time

    def __enter__(self):
        return self._time

    def __exit__(self, *args):
        pass

    def advance(self, delta):
        self._time += delta

def test_popitem_cache_empty_after_expire():
    """Test that cache is empty after items expire."""
    timer = CallableTimer()
    cache = TTLCache(maxsize=2, ttl=1, timer=timer)
    cache['x'] = 10
    cache['y'] = 20
    timer._time = 2
    with pytest.raises(KeyError, match='TTLCache is empty'):
        cache.popitem()
    assert len(cache) == 0
    assert 'x' not in cache
    assert 'y' not in cache

def test_popitem_non_expired_items_still_work():
    """Test that popitem works correctly when items are not expired."""
    timer = CallableTimer()
    cache = TTLCache(maxsize=3, ttl=math.inf, timer=timer)
    cache['a'] = 1
    cache['b'] = 2
    cache['c'] = 3
    key, value = cache.popitem()
    assert key == 'a'
    assert value == 1
    assert len(cache) == 2
    assert 'b' in cache
    assert 'c' in cache

def test_popitem_mixed_expired_and_valid():
    """Test popitem when some items expired and some didn't."""
    timer = CallableTimer()
    cache = TTLCache(maxsize=3, ttl=2, timer=timer)
    cache['old'] = 1
    cache['new'] = 2
    timer._time = 0
    cache['first'] = 100
    timer._time = 1
    cache['second'] = 200
    timer._time = 2
    cache['third'] = 300
    timer._time = 3
    with pytest.raises(KeyError, match='TTLCache is empty'):
        cache.popitem()
