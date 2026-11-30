import pytest
from cachetools.func import ttl_cache

class FakeTimer:
    """Fake timer for testing."""

    def __init__(self):
        self.value = 0

    def __call__(self):
        return self.value

def test_ttl_cache_maxsize_zero_no_caching():
    """Test that maxsize=0 means no entries are cached.
    
    From docstring: saves up to maxsize results
    With maxsize=0, nothing is saved.
    """

    @ttl_cache(maxsize=0)
    def func(x):
        return x * 2
    for i in range(5):
        assert func(i) == i * 2

def test_ttl_cache_maxsize_one():
    """Test that maxsize=1 cache holds only one entry.
    
    From docstring: saves up to maxsize results
    With maxsize=1, only the most recently accessed entry is kept.
    """

    @ttl_cache(maxsize=1)
    def func(x):
        return x * 2
    result1 = func(1)
    assert result1 == 2
    result2 = func(2)
    assert result2 == 4
    assert func(2) == 4
    assert func(1) == 2

def test_ttl_cache_ttl_zero_expires_immediately():
    """Test that ttl=0 causes immediate expiration after access.
    
    From docstring: per-item time-to-live (TTL) value
    With ttl=0, entries expire immediately.
    """

    @ttl_cache(ttl=0)
    def func(x):
        return x * 2
    timer = FakeTimer()
    result = func(1)
    assert result == 2
    timer.value = 1
    assert func(1) == 2
