import pytest
from cachetools import func

def test_rr_cache_maxsize_zero():
    """Test behavior with maxsize=0 (edge case: no items cached)."""
    calls = []

    @func.rr_cache(maxsize=0)
    def get_value(x):
        calls.append(x)
        return x * 2
    assert get_value(1) == 2
    assert len(calls) == 1
    assert get_value(2) == 4
    assert len(calls) == 2
    assert get_value(3) == 6
    assert len(calls) == 3

def test_rr_cache_partial_cache():
    """Test that cache works correctly when partially filled."""
    calls = []

    @func.rr_cache(maxsize=10)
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
    assert get_value(4) == 8
    assert get_value(5) == 10
    assert len(calls) == 5
    assert get_value(1) == 2
    assert get_value(2) == 4
    assert get_value(3) == 6
    assert get_value(4) == 8
    assert get_value(5) == 10
