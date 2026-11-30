import pytest
from cachetools.func import lfu_cache

def test_callable_maxsize_defaults():
    """Test default behavior when no maxsize provided."""

    @lfu_cache()
    def f(x):
        return x * 2
    assert f(1) == 2
    assert f(2) == 4
    assert f(3) == 6
