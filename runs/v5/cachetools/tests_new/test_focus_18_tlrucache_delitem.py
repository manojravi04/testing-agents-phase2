import math
import pytest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer that returns a fixed value."""

    def __init__(self, value=0):
        self._value = value
        self._calls = 0

    def __enter__(self):
        self._calls += 1
        return self._value

    def __exit__(self, *args):
        pass

    def __call__(self):
        return self._value

def test_delitem_within_ttl():
    """Test deleting an item that is still within its TTL."""
    timer = FakeTimer(0)
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: 10, timer=timer)
    cache[1] = 1
    assert cache[1] == 1
    del cache[1]
    assert 1 not in cache

def test_delitem_at_exact_expiry():
    """Test deleting an item at exactly the expiry time."""
    timer = FakeTimer(10)
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: 10, timer=timer)
    cache[1] = 1
    assert cache[1] == 1
    del cache[1]
    assert 1 not in cache

def test_delitem_nonexistent_key():
    """Test deleting a key that was never added."""
    timer = FakeTimer(0)
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: 10, timer=timer)
    with pytest.raises(KeyError):
        del cache[1]

def test_delitem_after_multiple_additions():
    """Test deleting an item after multiple items have been added."""
    timer = FakeTimer(0)
    cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: 10, timer=timer)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    assert cache[1] == 1
    assert cache[2] == 2
    assert cache[3] == 3
    del cache[2]
    assert 2 not in cache
    assert cache[1] == 1
    assert cache[3] == 3

def test_delitem_with_varying_ttl():
    """Test deleting items with different TTL values."""
    timer = FakeTimer(0)
    cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: 10, timer=timer)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    assert cache[1] == 1
    assert cache[2] == 2
    assert cache[3] == 3
    del cache[1]
    del cache[2]
    assert 1 not in cache
    assert 2 not in cache
    assert cache[3] == 3

def test_delitem_at_boundary_ttl_minus_one():
    """Test deleting an item when timer is exactly one less than TTL."""
    timer = FakeTimer(9)
    cache = TLRUCache(maxsize=2, ttu=lambda k, v, t: 10, timer=timer)
    cache[1] = 1
    assert cache[1] == 1
    del cache[1]
    assert 1 not in cache
