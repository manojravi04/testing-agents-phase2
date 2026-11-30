import pytest
from cachetools import TTLCache


class FakeTimer:
    """Fake timer for testing TTLCache."""
    def __init__(self, start=0):
        self.time = start
    
    def __call__(self):
        return self.time
    
    def __enter__(self):
        return self.time
    
    def __exit__(self, *args):
        pass


def test_contains_after_expiration():
    """Key should not be in cache after expiration.
    
    From docs: "Items that expire because they have exceeded their
    time-to-live will be no longer accessible"
    """
    cache = TTLCache(maxsize=1, ttl=10, timer=FakeTimer(0))
    cache['key'] = 'value'
    # expires = 0 + 10 = 10
    cache.timer.time = 11
    assert 'key' not in cache


def test_getitem_after_expiration():
    """Should raise KeyError when expired.
    
    From docs: "Items that expire because they have exceeded their
    time-to-live will be no longer accessible"
    """
    cache = TTLCache(maxsize=1, ttl=10, timer=FakeTimer(0))
    cache['key'] = 'value'
    # expires = 0 + 10 = 10
    cache.timer.time = 11
    with pytest.raises(KeyError):
        cache['key']


def test_delete_after_expiration():
    """Should raise KeyError when trying to delete expired item.
    
    From docs: "Items that expire because they have exceeded their
    time-to-live will be no longer accessible"
    """
    cache = TTLCache(maxsize=1, ttl=10, timer=FakeTimer(0))
    cache['key'] = 'value'
    # expires = 0 + 10 = 10
    cache.timer.time = 11
    with pytest.raises(KeyError):
        del cache['key']


def test_iter_after_expiration():
    """Should not iterate over expired keys.
    
    From docs: "Items that expire because they have exceeded their
    time-to-live will be no longer accessible"
    """
    cache = TTLCache(maxsize=2, ttl=10, timer=FakeTimer(0))
    cache['key1'] = 'value1'
    cache['key2'] = 'value2'
    # expires = 0 + 10 = 10
    cache.timer.time = 11
    keys = list(cache)
    assert set(keys) == set()






def test_popitem_after_expiration():
    """popitem() should raise KeyError when all items expired.
    
    From docs: "Remove and return the (key, value) pair least
    recently used that has not already expired"
    """
    cache = TTLCache(maxsize=1, ttl=10, timer=FakeTimer(0))
    cache['key'] = 'value'
    # expires = 0 + 10 = 10
    cache.timer.time = 11
    with pytest.raises(KeyError):
        cache.popitem()
