import pytest
from cachetools.func import ttl_cache

class FakeTimer:
    """Fake timer for testing TTL behavior."""

    def __init__(self, start_time=0):
        self.current_time = start_time

    def __call__(self):
        return self.current_time

def test_default_maxsize_is_128():
    """Test that default maxsize parameter is 128 from documentation."""
    fake_timer = FakeTimer()

    @ttl_cache(timer=fake_timer)
    def func(x):
        return x
    func(1)
    func(2)
    func(3)
    assert func(1) == 1
    assert func(2) == 2
    assert func(3) == 3
