import pytest
from cachetools import TTLCache

class FixedTimer:
    """Fake timer that returns a fixed value."""

    def __init__(self, value):
        self.value = value

    def __enter__(self):
        return self.value

    def __exit__(self, *args):
        pass

def test_iter_empty_cache():
    """Test iteration over an empty cache returns nothing."""
    cache = TTLCache(maxsize=3, ttl=10, timer=FixedTimer(0))
    assert list(cache) == []
