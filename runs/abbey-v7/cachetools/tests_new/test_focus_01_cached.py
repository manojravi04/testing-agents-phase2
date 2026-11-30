import pytest
import cachetools
from cachetools import cached, LRUCache, TTLCache
from cachetools.keys import hashkey

class TestCachedInfoParameter:
    """Test the info parameter which tracks hits and misses."""

class TestCachedNoneCache:
    """Test with cache=None (line 666)."""

    def test_cache_none_without_info(self):
        """Test cache=None without info parameter."""

        @cached(cache=None)
        def func(x):
            return x * 2
        result = func(1)
        assert result == 2
        result2 = func(1)
        assert result2 == 2

class TestCachedCacheClear:
    """Test cache_clear functionality."""

class TestCachedWithLock:
    """Test cached with lock parameter."""

class TestCachedBasicFunctionality:
    """Test basic cached decorator functionality."""

    def test_cached_with_lru_cache(self):
        """Test basic caching with LRUCache."""
        cache = LRUCache(maxsize=3)

        @cached(cache=cache)
        def func(x):
            return x * 2
        result1 = func(1)
        assert result1 == 2
        assert len(cache) == 1
        result2 = func(1)
        assert result2 == 2
        assert len(cache) == 1
        result3 = func(2)
        assert result3 == 4
        assert len(cache) == 2

    def test_cached_with_dict(self):
        """Test basic caching with dict."""
        cache = {}

        @cached(cache=cache)
        def func(x):
            return x * 2
        result1 = func(1)
        assert result1 == 2
        assert len(cache) == 1
        result2 = func(1)
        assert result2 == 2
        assert len(cache) == 1

class TestCachedKeyFunction:
    """Test custom key function."""

    def test_cached_with_custom_key(self):
        """Test cached with custom key function."""
        cache = LRUCache(maxsize=3)

        def custom_key(x):
            return str(x)

        @cached(cache=cache, key=custom_key)
        def func(x):
            return x * 2
        result1 = func(1)
        assert result1 == 2
        assert '1' in cache
        result2 = func('1')
        assert result2 == 2
        assert len(cache) == 1
