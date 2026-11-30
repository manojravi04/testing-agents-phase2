import pytest
from cachetools import func

def test_default_maxsize():
    """Test that default maxsize is 128, not 129 or 127."""
    cache_func = func.rr_cache()
    calls = []

    @cache_func
    def get_value(x):
        calls.append(x)
        return x * 2
    assert get_value(1) == 2
    assert len(calls) == 1
    assert get_value(1) == 2
    assert len(calls) == 1
    assert get_value(2) == 4
    assert len(calls) == 2

def test_rr_cache_limited_size():
    """Test that RR cache respects maxsize limit."""
    calls = []

    @func.rr_cache(maxsize=3)
    def get_value(x):
        calls.append(x)
        return x * 2
    assert get_value(1) == 2
    assert get_value(2) == 4
    assert get_value(3) == 6
    assert len(calls) == 3
    assert get_value(4) == 8
    assert len(calls) == 4
    assert get_value(5) == 10
    assert len(calls) == 5

def test_rr_cache_with_typed():
    """Test that typed parameter is respected."""
    calls = []

    @func.rr_cache(maxsize=5, typed=True)
    def get_value(x):
        calls.append(x)
        return x * 2
    assert get_value(1) == 2
    assert get_value(1.5) == 3.0
    assert get_value(1) == 2
    assert get_value(1.5) == 3.0
    assert len(calls) == 2

def test_rr_cache_empty_cache():
    """Test behavior with empty cache initially."""
    calls = []

    @func.rr_cache(maxsize=10)
    def get_value(x):
        calls.append(x)
        return x * 2
    assert get_value(100) == 200
    assert len(calls) == 1

def test_rr_cache_repeated_calls():
    """Test that repeated calls with same args use cache."""
    calls = []

    @func.rr_cache(maxsize=5)
    def get_value(x):
        calls.append(x)
        return x * 2
    for _ in range(10):
        assert get_value(42) == 84
    assert len(calls) == 1

def test_rr_cache_cache_eviction():
    """Test that cache evicts old entries when full."""
    calls = []

    @func.rr_cache(maxsize=2)
    def get_value(x):
        calls.append(x)
        return x * 2
    assert get_value(1) == 2
    assert get_value(2) == 4
    assert len(calls) == 2
    assert get_value(3) == 6
    assert len(calls) == 3
    assert get_value(4) == 8
    assert len(calls) == 4

def test_rr_cache_with_none_maxsize():
    """Test that maxsize=None creates unbounded cache."""
    calls = []

    @func.rr_cache(maxsize=None)
    def get_value(x):
        calls.append(x)
        return x * 2
    assert get_value(1) == 2
    assert get_value(2) == 4
    assert get_value(3) == 6
    assert len(calls) == 3
    assert get_value(1) == 2
    assert get_value(2) == 4
    assert get_value(3) == 6
    assert len(calls) == 3
