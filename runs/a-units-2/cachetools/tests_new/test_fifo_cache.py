"""Tests for fifo_cache from cachetools.func"""
import pytest
from cachetools.func import fifo_cache




class TestFIFOCacheCallableMaxsize:
    """Test fifo_cache with callable maxsize parameter"""

    def test_fifo_cache_callable_maxsize(self):
        """Test that fifo_cache works when maxsize is a callable returning int"""
        def maxsize_func():
            return 5

        @fifo_cache(maxsize=maxsize_func)
        def func(x):
            return x * 2

        assert func(1) == 2
        assert func(2) == 4









