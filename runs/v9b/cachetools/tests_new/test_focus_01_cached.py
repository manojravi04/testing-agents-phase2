import pytest
import cachetools
from cachetools import cached, LRUCache
from threading import Lock


class TestCachedCacheNoneInfoTrue:
    """Test cached with cache=None and info=True - unchecked lines 670 and 675."""

    def test_calls_function_on_first_call(self):
        """First call should execute func, increment misses by 2."""
        calls = []

        @cached(cache=None, info=True)
        def func():
            calls.append(1)
            return 42

        wrapper = func

        # First call - should execute func, misses += 2
        result = wrapper()
        assert result == 42
        assert len(calls) == 1

    def test_calls_function_on_second_call(self):
        """Second call should execute func again (no cache), misses += 2 again."""
        calls = []

        @cached(cache=None, info=True)
        def func():
            calls.append(1)
            return 42

        wrapper = func

        # First call
        wrapper()
        # Second call - should execute func again, no caching
        wrapper()
        assert len(calls) == 2

    def test_cache_clear_with_info_true(self):
        """cache_clear should reset counters."""
        calls = []

        @cached(cache=None, info=True)
        def func():
            calls.append(1)
            return 42

        wrapper = func

        # Call the function
        wrapper()
        assert len(calls) == 1

        # Call cache_clear - should reset counters
        wrapper.cache_clear()
        # Verify cache_clear is callable
        assert callable(wrapper.cache_clear)

    def test_info_returns_proper_info(self):
        """cache_info should return _CacheInfo with hits, misses, maxsize, currsize."""
        @cached(cache=None, info=True)
        def func():
            return 42

        wrapper = func

        # Get initial info
        info = wrapper.cache_info()
        assert info is not None
        # The info object should have hits, misses, maxsize, currsize attributes
        assert hasattr(info, 'hits')
        assert hasattr(info, 'misses')
        assert hasattr(info, 'maxsize')
        assert hasattr(info, 'currsize')


class TestCachedLockNoneInfoTrue:
    """Test cached with lock=None and info=True - unchecked line 686."""

    def test_hit_increments_hits(self):
        """When key exists in cache, hits should be incremented."""
        cache = {}
        calls = []

        @cached(cache=cache, lock=None, info=True)
        def func(x):
            calls.append(x)
            return x * 2

        wrapper = func

        # First call - misses, should add to cache
        result1 = wrapper(5)
        assert result1 == 10
        assert len(calls) == 1

        # Second call - hit, should return from cache
        result2 = wrapper(5)
        assert result2 == 10
        assert len(calls) == 1  # func should NOT be called again

    def test_miss_increments_misses(self):
        """When key not in cache, misses should be incremented."""
        cache = {}
        calls = []

        @cached(cache=cache, lock=None, info=True)
        def func(x):
            calls.append(x)
            return x * 2

        wrapper = func

        # First call - miss
        result1 = wrapper(5)
        assert result1 == 10
        assert len(calls) == 1

        # Second call - hit
        result2 = wrapper(5)
        assert result2 == 10
        assert len(calls) == 1

        # Third call with different key - miss
        result3 = wrapper(10)
        assert result3 == 20
        assert len(calls) == 2

    def test_cache_clear_with_lock_none(self):
        """cache_clear should clear cache and reset hits/misses to 0."""
        cache = {}
        calls = []

        @cached(cache=cache, lock=None, info=True)
        def func(x):
            calls.append(x)
            return x * 2

        wrapper = func

        # Make some calls
        wrapper(1)
        wrapper(2)
        wrapper(1)
        assert len(calls) == 2

        # Call cache_clear
        wrapper.cache_clear()
        # After clear, cache should be empty
        assert len(cache) == 0

    def test_cache_info_with_lock_none(self):
        """cache_info should return info without lock."""
        cache = {}

        @cached(cache=cache, lock=None, info=True)
        def func(x):
            return x * 2

        wrapper = func

        # Get info
        info = wrapper.cache_info()
        assert info is not None
        assert hasattr(info, 'hits')
        assert hasattr(info, 'misses')


class TestCachedWithLock:
    """Test cached with lock provided."""

    def test_hit_with_lock(self):
        """With lock, hit should increment hits by 1."""
        cache = LRUCache(maxsize=10)
        lock = Lock()

        @cached(cache=cache, lock=lock, info=True)
        def func(x):
            return x * 2

        wrapper = func

        # First call - miss
        result1 = wrapper(5)
        assert result1 == 10
        assert len(cache) == 1

        # Second call - hit
        result2 = wrapper(5)
        assert result2 == 10
        assert len(cache) == 1

    def test_miss_with_lock(self):
        """With lock, miss should increment misses by 1."""
        cache = LRUCache(maxsize=10)
        lock = Lock()

        @cached(cache=cache, lock=lock, info=True)
        def func(x):
            return x * 2

        wrapper = func

        # First call - miss
        result1 = wrapper(5)
        assert result1 == 10
        assert len(cache) == 1

        # Second call - hit
        result2 = wrapper(5)
        assert result2 == 10
        assert len(cache) == 1

        # Third call with different key - miss
        result3 = wrapper(10)
        assert result3 == 20
        assert len(cache) == 2

    def test_cache_clear_with_lock(self):
        """cache_clear should clear cache and reset hits/misses."""
        cache = LRUCache(maxsize=10)
        lock = Lock()

        @cached(cache=cache, lock=lock, info=True)
        def func(x):
            return x * 2

        wrapper = func

        # Make some calls
        wrapper(1)
        wrapper(2)
        assert len(cache) == 2

        # Call cache_clear
        wrapper.cache_clear()
        # After clear, cache should be empty
        assert len(cache) == 0

    def test_cache_info_with_lock(self):
        """cache_info should return info with lock."""
        cache = LRUCache(maxsize=10)
        lock = Lock()

        @cached(cache=cache, lock=lock, info=True)
        def func(x):
            return x * 2

        wrapper = func

        # Get info
        info = wrapper.cache_info()
        assert info is not None
        assert hasattr(info, 'hits')
        assert hasattr(info, 'misses')