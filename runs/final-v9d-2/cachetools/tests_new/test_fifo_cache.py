"""Tests for fifo_cache decorator - testing documented behavior."""

import pytest
from cachetools.func import fifo_cache
















def test_fifo_same_as_lfu_defaults():
    """Test that fifo_cache and lfu_cache have the same default maxsize.
    
    Both have maxsize=128 in documentation.
    """
    from cachetools.func import lfu_cache
    
    @fifo_cache
    def func1(x):
        return x
    
    @lfu_cache
    def func2(x):
        return x
    
    c1 = func1.cache
    c2 = func2.cache
    
    assert c1.maxsize == c2.maxsize, f"FIFO maxsize {c1.maxsize} should equal LFU maxsize {c2.maxsize}"
    assert c1.maxsize == 128, f"FIFO default maxsize should be 128"
