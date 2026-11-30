# Test plan for cached bugs:
# line 686: hits += 0 - should be hits += 1 (odd one out: other lines use += 1)
#   reached when: info=True, lock is None, cache is not None and not a Cache/Mapping
# line 670: misses += 2 - should be misses += 1 (odd one out: other lines use += 1)
#   reached when: info=True, cache is None
# line 675: hits = misses = 1 - should be hits = misses = 0 (odd one out: other lines use 0)
#   reached when: info=True, cache is None, after cache_clear
# line 664: return _CacheInfo(hits, misses, 0, 1) - currsize should be 0 not 1
#   reached when: info=True, cache is not None and not a Cache/Mapping
# line 700: hits = misses = 0 - this is correct, existing test coverage

import pytest
from cachetools import cached, Cache, LRUCache


class FakeClock:
    def __init__(self):
        self.time = 0

    def tick(self):
        self.time += 1


def test_cached_info_none_cache_misses_increment():
    """Test that misses increments by 1 on each call when cache is None.
    
    When cache is None and info=True, the wrapper increments misses on each call.
    The expected behavior is misses += 1 per call (one miss per call).
    """
    @cached(cache=None, info=True)
    def func(x):
        return x * 2
    
    # Multiple calls with same argument - all should be misses since cache is None
    func(1)
    func(1)
    func(1)
    
    info = func.cache_info()
    # After 3 calls, should have 3 misses (one per call)
    assert info.misses == 3


def test_cached_info_none_cache_clear_resets_to_zero():
    """Test that cache_clear resets hits and misses to 0 when cache is None.
    
    When cache is None and info=True, cache_clear should reset counters to 0.
    The expected behavior is hits = misses = 0 after clear.
    """
    @cached(cache=None, info=True)
    def func(x):
        return x
    
    # Make some calls
    func(1)
    func(2)
    
    # Clear the cache
    func.cache_clear()
    
    # Counters should be reset to 0
    info = func.cache_info()
    assert info.hits == 0
    assert info.misses == 0


def test_cached_info_dict_cache_hit_count():
    """Test that hits increments correctly for dict cache with info=True.
    
    When using a dict as cache with info=True and lock=None, hits should increment
    when a key is found in the cache.
    """
    @cached(cache={}, info=True)
    def func(x):
        return x * 2
    
    # First call - miss (key not in cache)
    func(1)
    
    # Second call - hit (key now in cache)
    func(1)
    
    info = func.cache_info()
    assert info.hits == 1
    assert info.misses == 1






def test_cached_info_none_cache_currsize_is_zero():
    """Test that currsize is 0 when cache is None.
    
    When cache is None and info=True, the cache_info should return currsize=0
    since there is no actual cache to measure.
    """
    @cached(cache=None, info=True)
    def func(x):
        return x
    
    func(1)
    func(2)
    
    info = func.cache_info()
    # currsize should be 0 when cache is None
    assert info.currsize == 0








