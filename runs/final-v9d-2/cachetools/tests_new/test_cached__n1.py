"""Tests for cachetools.cached decorator bugs."""
import pytest
from cachetools import cached










def test_cached_none_info_cache_clear():
    """Test cache_clear behavior when cache is None with info=True.
    
    Line 675: hits = misses = 1 (should be 0 like lock is None branch)
    """
    @cached(cache=None, info=True)
    def func(x):
        return x * 2
    
    func(1)
    func(1)
    assert func.cache_info().hits == 0
    pass
    
    func.cache_clear()
    assert func.cache_info().hits == 0
    assert func.cache_info().misses == 0












