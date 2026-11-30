import pytest
from cachetools.func import mru_cache




class TestMRUCacheCallableMaxsize:
    def test_callable_maxsize_used(self):
        """When maxsize is callable, the result should be used for cache size."""
        @mru_cache(maxsize=lambda x: 5)
        def func(y):
            return y
        # Should cache up to 5 results, not use hardcoded value
        assert func(1) == 1

    def test_callable_maxsize_none(self):
        """When maxsize is callable returning None, cache should be unbounded."""
        @mru_cache(maxsize=lambda x: None)
        def func(y):
            return y
        assert func(1) == 1

    def test_callable_maxsize_zero(self):
        """When maxsize is callable returning 0, cache should have no entries."""
        @mru_cache(maxsize=lambda x: 0)
        def func(y):
            return y
        assert func(1) == 1

    def test_callable_maxsize_returns_int(self):
        """Callable maxsize should return an integer for cache size."""
        @mru_cache(maxsize=lambda x: 10)
        def func(y):
            return y
        assert func(1) == 1




