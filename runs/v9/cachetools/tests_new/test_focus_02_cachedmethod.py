import pytest
from cachetools import LRUCache, cachedmethod, keys

def test_cache_none_with_valid_cache_mixed():
    """Test when cache sometimes returns None, sometimes a valid cache.
    This tests the edge case where cache(self) behavior varies.
    """
    call_count = [0]
    cache_returns_none_count = [0]

    def cache_func(self):
        cache_returns_none_count[0] += 1
        return None

    class TestClass:

        @cachedmethod(cache_func)
        def get(self, value):
            call_count[0] += 1
            return value * 2
    obj = TestClass()
    assert obj.get(5) == 10
    assert call_count[0] == 1
    assert cache_returns_none_count[0] == 1
    assert obj.get(5) == 10
    assert call_count[0] == 2
    assert cache_returns_none_count[0] == 2
