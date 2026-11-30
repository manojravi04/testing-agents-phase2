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

def test_mru_cache_maxsize_none():
    """Test maxsize=None - unbounded cache."""
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter('always')
        decorator = func.mru_cache(maxsize=None)
    assert len(w) == 1
    assert issubclass(w[0].category, DeprecationWarning)
    f, call_count = _make_test_function()
    decorated = decorator(f)
    for i in range(100):
        decorated(i)
    assert call_count[0] == 100
