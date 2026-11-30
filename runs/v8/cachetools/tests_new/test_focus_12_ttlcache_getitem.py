import math
import pytest
from cachetools import TTLCache

class Timer:

    def __init__(self, start=0):
        self._start = start
        self._value = start

    def __call__(self):
        return self._value

    def advance(self, delta):
        self._value += delta

def test_missing_key_raises_keyerror():
    """Test that accessing a missing key raises KeyError."""
    timer = Timer()
    cache = TTLCache(maxsize=5, ttl=10, timer=timer)
    with pytest.raises(KeyError):
        cache[1]

def test_item_within_ttl_returns_value():
    """Test that an item within its TTL returns the cached value."""
    timer = Timer(0)
    cache = TTLCache(maxsize=5, ttl=10, timer=timer)
    cache[1] = 100
    assert cache[1] == 100

def test_item_at_exact_expiry_is_not_expired():
    """Test that an item at exactly the expiry time is still valid.
    
    According to the spec, timer() <= link.expires means not expired.
    When timer() equals expires, the item should still be accessible.
    """
    timer = Timer(0)
    cache = TTLCache(maxsize=5, ttl=10, timer=timer)
    cache[1] = 100
    assert cache[1] == 100
    timer.advance(10)
    assert cache[1] == 100

def test_item_just_past_expiry_is_expired():
    """Test that an item just past its expiry time raises KeyError.
    
    When timer() > expires, the item is expired and __missing__ is called.
    """
    timer = Timer(0)
    cache = TTLCache(maxsize=5, ttl=10, timer=timer)
    cache[1] = 100
    timer.advance(10.0001)
    with pytest.raises(KeyError):
        cache[1]

def test_item_well_past_expiry_is_expired():
    """Test that an item well past its expiry time raises KeyError."""
    timer = Timer(0)
    cache = TTLCache(maxsize=5, ttl=10, timer=timer)
    cache[1] = 100
    timer.advance(100)
    with pytest.raises(KeyError):
        cache[1]

def test_accessing_valid_item_does_not_expire():
    """Test that accessing a valid item does not cause it to expire."""
    timer = Timer(0)
    cache = TTLCache(maxsize=5, ttl=10, timer=timer)
    cache[1] = 100
    assert cache[1] == 100
    timer.advance(100)
    with pytest.raises(KeyError):
        cache[1]
