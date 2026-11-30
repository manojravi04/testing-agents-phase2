import warnings
import pytest
from cachetools import func

def _count_calls(f):
    """Wrapper to count how many times f is called."""
    count = [0]

    def wrapper(*args, **kwargs):
        count[0] += 1
        return f(*args, **kwargs)
    return wrapper

def _make_test_function():
    """Create a simple test function that returns its call count."""
    call_count = [0]

    def f(x):
        call_count[0] += 1
        return x
    return (f, call_count)

def test_mru_cache_none_maxsize():
    """Test that maxsize=None disables caching (unbounded)."""
    with warnings.catch_warnings(record=True):
        warnings.simplefilter('always')
        decorator = func.mru_cache(maxsize=None)
    f, call_count = _make_test_function()
    decorated = decorator(f)
    decorated(1)
    decorated(2)
    decorated(3)
    assert call_count[0] == 3

def test_mru_cache_at_boundary():
    """Test behavior at the cache boundary."""
    with warnings.catch_warnings(record=True):
        warnings.simplefilter('always')
        decorator = func.mru_cache(maxsize=3)
    f, call_count = _make_test_function()
    decorated = decorator(f)
    for i in range(3):
        decorated(i)
    assert call_count[0] == 3
    decorated(4)
    assert call_count[0] == 4
    result = decorated(2)
    assert result == 2

def test_mru_cache_single_entry():
    """Test with maxsize=1."""
    with warnings.catch_warnings(record=True):
        warnings.simplefilter('always')
        decorator = func.mru_cache(maxsize=1)
    f, call_count = _make_test_function()
    decorated = decorator(f)
    decorated(1)
    assert call_count[0] == 1
    decorated(1)
    assert call_count[0] == 1
    decorated(2)
    assert call_count[0] == 2
