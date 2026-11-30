import warnings
import pytest
from cachetools.func import mru_cache

class TestMRUCacheCallableMaxsize:
    """Test mru_cache when maxsize is callable (line 92)."""

class TestMRUCacheDefaultMaxsize:
    """Test mru_cache with default maxsize=128."""

class TestMRUCacheNoneMaxsize:
    """Test mru_cache with maxsize=None (unbounded cache)."""

    def test_none_maxsize_unbounded(self):
        """Test that maxsize=None creates unbounded cache."""
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter('always')
            decorator = mru_cache(maxsize=None)
        assert len(w) == 1

        @decorator
        def func(x):
            return x
        assert func(1) == 1
        assert func(2) == 2
        assert func(3) == 3

class TestMRUCacheTyped:
    """Test mru_cache with typed=True."""

class TestMRUCacheCacheBehavior:
    """Test actual cache behavior and eviction."""

class TestMRUCacheCacheSize:
    """Test cache size limits."""

class TestMRUCacheWithDeprecation:
    """Test deprecation warning is raised."""

class TestMRUCacheMultipleCalls:
    """Test multiple calls to decorated function."""
