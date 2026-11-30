"""Tests for cachetools.cached decorator bugs."""
import pytest
from cachetools import cached






def test_cached_dict_cache_clear_resets_counters():
    """Test that cache_clear resets counters to 0.
    
    Line 700: hits = misses = 0 (consistent with lock is not None branch)
    """
    @cached(cache={}, info=True)
    def func(x):
        return x * 2
    
    func(1)
    func(1)
    assert func.cache_info().hits == 1
    assert func.cache_info().misses == 1
    
    func.cache_clear()
    assert func.cache_info().hits == 0
    assert func.cache_info().misses == 0


def test_cached_none_info_misses_counter():
    """Test misses counter when cache is None with info=True.
    
    Line 670: misses += 2 (reached only when: info; and cache is None)
    """
    @cached(cache=None, info=True)
    def func(x):
        return x * 2
    
    func(1)
    assert func.cache_info().misses == 1




def test_cached_none_info_getinfo_defaults():
    """Test getinfo() defaults when cache is not Cache or Mapping.
    
    Line 664: return _CacheInfo(hits, misses, 0, 1) (0 and 1 should both be 0)
    """
    @cached(cache=None, info=True)
    def func(x):
        return x * 2
    
    info = func.cache_info()
    assert info.hits == 0
    assert info.misses == 0
    assert info.maxsize == 0
    assert info.currsize == 0










