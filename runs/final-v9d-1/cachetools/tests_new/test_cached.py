"""Tests for cached decorator bugs."""

import pytest
from cachetools import cached


class CountedLock:
    """Fake lock for testing."""
    def __init__(self):
        self.count = 0

    def __enter__(self):
        self.count += 1

    def __exit__(self, *exc):
        pass


class TestCachedInfo:
    """Test cached decorator with info=True."""
    
    def test_cache_none_miss_count(self):
        """Test misses are counted when cache is None (line 670)."""
        @cached(cache=None, info=True)
        def func(x):
            return x
        
        func(1)
        info = func.cache_info()
        assert info.misses == 1, f"Expected 1 miss, got {info.misses}"
        assert info.hits == 0, f"Expected 0 hits, got {info.hits}"
    
    
    
    def test_cache_none_clear(self):
        """Test cache_clear resets counters (line 675)."""
        @cached(cache=None, info=True)
        def func(x):
            return x
        
        func(1)
        func(1)
        func.cache_clear()
        info = func.cache_info()
        assert info.misses == 0, f"Expected 0 misses after clear, got {info.misses}"
        assert info.hits == 0, f"Expected 0 hits after clear, got {info.hits}"
    
    
    def test_cache_dict_hit_count(self):
        """Test hits are counted with dict cache (line 686)."""
        @cached(cache={}, info=True)
        def func(x):
            return x
        
        func(1)
        func(1)
        info = func.cache_info()
        assert info.hits == 1, f"Expected 1 hit, got {info.hits}"
        assert info.misses == 1, f"Expected 1 miss, got {info.misses}"
    
    
    
    
    
    
    
    
