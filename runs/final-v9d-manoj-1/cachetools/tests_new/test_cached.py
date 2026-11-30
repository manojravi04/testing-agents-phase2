"""Tests for cached decorator bugs."""

import pytest
from cachetools import cached, _CacheInfo


class TestInfoTrueCacheNoneLockNoneMissIncrement:
    """Test cached with info=True, cache=None, lock=None miss counter.
    
    Bug: line 670 has `misses += 2` but should be `misses += 1`.
    """
    def test_miss_increments_by_one(self):
        """Each miss should increment misses counter by 1, not 2."""
        @cached(cache=None, info=True, lock=None)
        def func():
            return 'result'
        
        func()  # first miss
        assert func.cache_info().misses == 1
        func()  # second miss
        assert func.cache_info().misses == 2


class TestInfoTrueCacheNoneLockNoneClear:
    """Test cached with info=True, cache=None, lock=None after clear.
    
    Bug: line 675 has `hits = misses = 1` but should be `hits = misses = 0`.
    """
    def test_clear_resets_counters(self):
        """cache_clear should reset both hits and misses to 0."""
        @cached(cache=None, info=True, lock=None)
        def func():
            return 'result'
        
        func()  # miss
        func.cache_clear()
        assert func.cache_info().hits == 0
        assert func.cache_info().misses == 0








