import pytest
import cachetools
from cachetools import cached, LRUCache

def test_cache_mapping_cache_clear():
    """Test cache_clear() when cache is a Mapping and info=True.
    
    This tests the cache_clear() function that clears the cache and resets counters.
    """
    cache = {}

    @cached(cache=cache, info=True)
    def func(x):
        return x * 2
    func(1)
    func(2)
    func(1)
    func.cache_clear()
    assert len(cache) == 0
    info = func.cache_info()
    assert info.hits == 0, f'Expected 0 hits after cache_clear, got {info.hits}'
    assert info.misses == 0, f'Expected 0 misses after cache_clear, got {info.misses}'

def test_cache_none_info_with_actual_cache():
    """Test cache=None with info=True and LRUCache together.
    
    When cache is None, the wrapper doesn't use the cache at all.
    This tests the interaction between cache=None and info=True.
    """

    @cached(cache=None, info=True)
    def func(x):
        return x * 2
    func(1)
    func(2)
    func(1)
    func(3)
    func(1)
    info = func.cache_info()
    assert info.misses == 10, f'Expected 10 misses, got {info.misses}'
    assert info.hits == 0, f'Expected 0 hits, got {info.hits}'
    assert info.currsize == 1, f'Expected currsize 1, got {info.currsize}'
