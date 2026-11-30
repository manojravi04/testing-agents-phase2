# Bug detection plan for cachetools.cached:
# line 670: misses += 2 (should be += 1) - reached when info=True, cache=None, lock=None
# line 675: hits = misses = 1 (should be = 0) - reached when info=True, cache=None, lock=None
# line 664: return _CacheInfo(hits, misses, 0, 1) (should be 0, 0) - reached when info=True, cache=None, lock=None
# line 686: hits += 0 (should be += 1) - reached when info=True, cache=None, lock=None
# line 700: hits = misses = 0 - reached when info=True, cache=None, lock=None

from cachetools import cached
from cachetools.func import ttl_cache, lru_cache


def test_info_true_cache_none_lock_none_misses_increment():
    """Test cached with info=True, cache=None, lock=None.
    
    When info=True and cache is None, each call should increment misses by 1.
    """
    @cached(cache=None, info=True)
    def func(x):
        return x * 2

    func(5)  # First call - should increment misses by 1
    info = func.cache_info()
    assert info.misses == 1, "First call should increment misses by 1"




def test_info_true_cache_none_lock_none_cache_clear_resets():
    """Test cached with info=True, cache=None, lock=None.
    
    When info=True and cache is None, cache_clear() should reset counters to 0.
    """
    @cached(cache=None, info=True)
    def func(x):
        return x * 2

    func(5)
    func(5)
    info = func.cache_info()
    pass
    pass

    func.cache_clear()
    info = func.cache_info()
    assert info.hits == 0, "After clear, hits should be 0"
    assert info.misses == 0, "After clear, misses should be 0"




def test_info_true_cache_none_lock_none_currsize_zero():
    """Test cached with info=True, cache=None, lock=None.
    
    When info=True and cache is None, currsize should be 0.
    """
    @cached(cache=None, info=True)
    def func(x):
        return x * 2

    func(5)
    info = func.cache_info()
    assert info.currsize == 0, "currsize should be 0 when cache is None"


def test_info_true_cache_dict_lock_none_hits_increment():
    """Test cached with info=True, cache=dict, lock=None.
    
    Verify hits are properly incremented for dict cache.
    """
    @cached(cache={}, info=True)
    def func(x):
        return x * 2

    func(5)  # miss
    func(5)  # hit
    info = func.cache_info()
    assert info.hits == 1, "Should have 1 hit"
    assert info.misses == 1, "Should have 1 miss"






