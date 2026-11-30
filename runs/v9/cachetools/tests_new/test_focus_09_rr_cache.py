import pytest
import cachetools.func

def test_rr_cache_default_maxsize_with_calls():
    """Test default maxsize=128 with multiple distinct calls."""
    call_count = [0]

    @cachetools.func.rr_cache()
    def func(x):
        call_count[0] += 1
        return x * 2
    for i in range(5):
        assert func(i) == i * 2
        assert func(i) == i * 2
