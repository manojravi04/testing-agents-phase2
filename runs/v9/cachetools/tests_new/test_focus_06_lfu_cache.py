import pytest
from cachetools.func import lfu_cache

def test_default_maxsize():
    """Test that default maxsize is 128 as documented."""
    call_count = [0]

    @lfu_cache()
    def f(x):
        call_count[0] += 1
        return x
    for i in range(200):
        f(i)
    assert len(f.cache) <= 128

def test_lfu_zero_maxsize():
    """Test maxsize=0 edge case."""

    @lfu_cache(maxsize=0)
    def f(x):
        return x
    result = f(1)
    assert result == 1
    assert len(f.cache) == 0
