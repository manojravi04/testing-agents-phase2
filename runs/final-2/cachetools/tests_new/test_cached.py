# Test plan:
# line 664: reached by @cached(cache=[], info=True); documented result: _CacheInfo(0,0,0,0)
# line 670: reached by @cached(cache=None, info=True); documented result: misses += 1
# line 675: reached by @cached(cache=None, info=True).cache_clear(); documented result: hits = misses = 0
# line 686: reached by @cached(cache=[], lock=None, info=True); documented result: hits += 1


from cachetools import cached
import pytest




def test_cached_none_cache_miss_count():
    """Test that None cache with info=True increments misses correctly.
    
    When cache is None and info=True, misses should increment by 1 per call.
    """
    @cached(cache=None, info=True)
    def func(x):
        return x * 2
    
    func(1)
    info = func.cache_info()
    assert info.misses == 1


def test_cached_none_cache_clear():
    """Test that None cache with info=True resets counters to 0 on clear.
    
    When cache is None and info=True, cache_clear() should reset both hits
    and misses to 0.
    """
    @cached(cache=None, info=True)
    def func(x):
        return x * 2
    
    func(1)
    func.cache_clear()
    info = func.cache_info()
    assert info.hits == 0
    assert info.misses == 0
















