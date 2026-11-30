import pytest
from cachetools import cached, LRUCache

class TestCachedInfoTrue:
    """Tests for cached with info=True, checking the unchecked lines."""

class TestCachedLockNone:
    """Tests for cached with lock=None, checking line 686."""

class TestCachedInfoTrueMapping:
    """Tests for cached with info=True and Mapping cache."""

    def test_mapping_cache_info_true(self):
        """Test cached with info=True and dict cache."""
        cache = {}
        calls = []

        @cached(cache=cache, info=True)
        def func(x):
            calls.append(x)
            return x * 2
        result = func(1)
        assert result == 2
        assert len(calls) == 1
        assert len(cache) == 1
        result = func(1)
        assert result == 2
        assert len(calls) == 1
        info = func.cache_info()
        assert info.hits == 1
        assert info.misses == 1
        assert info.maxsize is None
        assert info.currsize == 1

class TestCachedNoInfo:
    """Tests for cached with info=False."""

    def test_none_cache_no_info(self):
        """Test cached with cache=None, info=False."""
        calls = []

        @cached(cache=None, info=False)
        def func():
            calls.append(1)
            return 42
        result = func()
        assert result == 42
        assert len(calls) == 1
        result = func()
        assert result == 42
        assert len(calls) == 2
        func.cache_clear()

class TestCachedWithLock:
    """Tests for cached with lock provided."""

    def test_with_lock_hit_miss(self):
        """Test cached with lock parameter."""
        cache = LRUCache(maxsize=10)
        calls = []
        lock = type('Lock', (), {'__enter__': lambda s: None, '__exit__': lambda s, *a: None})()

        @cached(cache=cache, lock=lock, info=True)
        def func(x):
            calls.append(x)
            return x * 2
        result = func(1)
        assert result == 2
        assert len(calls) == 1
        result = func(1)
        assert result == 2
        assert len(calls) == 1
        info = func.cache_info()
        assert info.hits == 1
        assert info.misses == 1
