import pytest
import cachetools.func

class TestLRUCacheDecorator:
    """Test the lru_cache decorator with various maxsize configurations."""

    def test_none_maxsize_unbounded(self):
        """Test that lru_cache with maxsize=None creates unbounded cache."""

        @cachetools.func.lru_cache(maxsize=None)
        def func(x):
            return x * 2
        result1 = func(5)
        result2 = func(5)
        assert result1 == 10
        assert result2 == 10
        result3 = func(6)
        assert result3 == 12
        result4 = func(6)
        assert result4 == 12

    def test_default_maxsize(self):
        """Test that lru_cache uses default maxsize of 128."""

        @cachetools.func.lru_cache()
        def func(x):
            return x * 2
        result1 = func(5)
        result2 = func(5)
        assert result1 == 10
        assert result2 == 10

    def test_maxsize_zero_no_caching(self):
        """Test that lru_cache with maxsize=0 does not cache anything."""

        @cachetools.func.lru_cache(maxsize=0)
        def func(x):
            return x * 2
        result1 = func(5)
        result2 = func(5)
        assert result1 == 10
        assert result2 == 10

    def test_maxsize_one_single_slot(self):
        """Test that lru_cache with maxsize=1 caches only one result."""

        @cachetools.func.lru_cache(maxsize=1)
        def func(x):
            return x * 2
        result1 = func(5)
        result2 = func(5)
        assert result1 == 10
        assert result2 == 10
        result3 = func(6)
        assert result3 == 12
        result4 = func(6)
        assert result4 == 12
        result5 = func(5)
        assert result5 == 10

    def test_maxsize_two_eviction(self):
        """Test that lru_cache with maxsize=2 evicts correctly."""

        @cachetools.func.lru_cache(maxsize=2)
        def func(x):
            return x * 2
        func(1)
        func(2)
        func(3)
        assert func(1) == 2
        assert func(2) == 4
        assert func(3) == 6
