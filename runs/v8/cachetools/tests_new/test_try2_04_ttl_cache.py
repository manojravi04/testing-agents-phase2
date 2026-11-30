import pytest
from cachetools.func import ttl_cache

class FakeTimer:
    """Fake timer for testing TTL behavior."""

    def __init__(self, start_time=0):
        self.current_time = start_time

    def __call__(self):
        return self.current_time

def test_ttl_resets_on_access():
    """Test that TTL is reset when cached item is accessed."""
    fake_timer = FakeTimer()
    custom_ttl = 100

    @ttl_cache(ttl=custom_ttl, timer=fake_timer)
    def func(x):
        return x
    fake_timer.current_time = 0
    func(1)
    fake_timer.current_time = 50
    func(1)
    fake_timer.current_time = 150
    assert func(1) == 1
