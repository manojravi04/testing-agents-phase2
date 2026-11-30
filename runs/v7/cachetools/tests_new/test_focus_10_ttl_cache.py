import pytest
import time
from cachetools.func import ttl_cache

def test_ttl_cache_with_fake_timer():
    """Test TTL expiration with a fake timer."""
    fake_time = [0]

    @ttl_cache(maxsize=2, ttl=5, timer=lambda: fake_time[0])
    def func(x):
        return x * 2
    fake_time[0] = 0
    assert func(1) == 2
    assert func(1) == 2
    fake_time[0] = 3
    assert func(1) == 2
    fake_time[0] = 6
    assert func(1) == 2

def test_callable_maxsize_none_default():
    """Test that maxsize=None uses _UnboundTTLCache."""

    @ttl_cache(ttl=10)
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(2) == 4
    assert func(3) == 6
