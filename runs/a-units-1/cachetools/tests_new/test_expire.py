"""Test expire method in TTLCache."""
import time
import cachetools


def test_expire_with_none_time():
    """When time is None, expire should use current time."""
    cache = cachetools.TTLCache(maxsize=1, ttl=1)
    cache['a'] = 1
    # Call expire with time=None (default)
    expired = list(cache.expire())
    # Should not expire anything immediately
    assert len(expired) == 0


def test_expire_with_past_time():
    """When a past time is passed, expired items should be removed."""
    cache = cachetools.TTLCache(maxsize=1, ttl=1)
    cache['a'] = 1
    # Use monotonic time to be consistent with cache's internal time
    now = cache.timer()
    # Pass a time that's 1 second in the past (item expires at now + 1)
    past_time = now - 10
    expired = list(cache.expire(past_time))
    # Item should be expired because past_time < expires
    assert len(expired) == 1
    assert expired[0][0] == 'a'


def test_expire_with_future_time():
    """When a future time is passed, items should not be expired."""
    cache = cachetools.TTLCache(maxsize=1, ttl=1)
    cache['a'] = 1
    # Use monotonic time to be consistent with cache's internal time
    now = cache.timer()
    # Pass a time that's 10 seconds in the future
    future_time = now + 10
    expired = list(cache.expire(future_time))
    # Item should NOT be expired because future_time > expires
    assert len(expired) == 0
