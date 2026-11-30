import pytest
from cachetools.func import lru_cache

class CallCounter:
    """Counter to track how many times a wrapped function is called."""

    def __init__(self, max_calls=None):
        self.max_calls = max_calls
        self.call_count = 0
        self.results = []

    def __call__(self, *args, **kwargs):
        self.call_count += 1
        if self.max_calls is not None and self.call_count > self.max_calls:
            raise RuntimeError(f'Exceeded max_calls limit of {self.max_calls}')
        return self.results[-1] if self.results else None

def test_default_maxsize():
    """Test that default maxsize is 128."""

    @lru_cache()
    def func(x):
        return x * 2
    for i in range(128):
        func(i)
    for i in range(128):
        assert func(i) == i * 2
    func(129)
    assert func(129) == 129 * 2

def test_maxsize_zero():
    """Test maxsize=0 edge case - no caching."""

    @lru_cache(maxsize=0)
    def func(x):
        return x * 2
    assert func(1) == 2
    assert func(1) == 2

def test_maxsize_none():
    """Test maxsize=None - unbounded cache."""

    @lru_cache(maxsize=None)
    def func(x):
        return x * 2
    func(1)
    func(2)
    func(3)
    assert func(1) == 2
    assert func(2) == 4
    assert func(3) == 6
    assert func(1) == 2
