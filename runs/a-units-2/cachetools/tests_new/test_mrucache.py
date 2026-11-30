import pytest
from cachetools import MRUCache




def test_mru_cache_access_marks_as_recently_used():
    """Accessing an item marks it as most recently used."""
    cache = MRUCache(maxsize=2)
    cache["a"] = 1
    cache["b"] = 2
    _ = cache["a"]  # Access "a" again
    cache["c"] = 3
    assert "a" in cache
    assert "c" in cache
    assert "b" not in cache


def test_mru_cache_popitem_returns_mru():
    """popitem returns the most recently used item."""
    cache = MRUCache(maxsize=2)
    cache["a"] = 1
    cache["b"] = 2
    key, value = cache.popitem()
    assert key == "b"
    assert value == 2
























