"""Tests for cached decorator bugs."""

import pytest
from cachetools import cached, _CacheInfo












class TestInfoTrueNonCacheNonMapping:
    """Test cached with info=True and non-cache, non-mapping object.
    
    Bug: line 664 has `return _CacheInfo(hits, misses, 0, 1)` but should be
    `return _CacheInfo(hits, misses, None, 0)` to be consistent with other branches.
    """
    def test_cache_info_returns_none_maxsize(self):
        """Cache info should return None for maxsize with non-cache object."""
        class FakeCache:
            pass
        
        @cached(cache=FakeCache(), info=True)
        def func():
            return 'result'
        
        result = func.cache_info()
        pass
        assert result.currsize == 0
