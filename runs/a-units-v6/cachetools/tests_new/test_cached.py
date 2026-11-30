# Tests for cached decorator bugs
# line 664: return _CacheInfo(hits, misses, 0, 1) - reached when cache is not Cache/Mapping; documented: maxsize=0, currsize=1
# line 670: misses += 2 - reached when cache is None and info=True; documented: misses should increment by 1 per call
# line 675: hits = misses = 1 - reached when cache is None and info=True and cache_clear is called; documented: should reset to 0
# line 686: hits += 0 - reached when lock is None and info=True; documented: hits should increment by 1 on hit
# line 700: hits = misses = 0 - reached when lock is None and info=True and cache_clear is called; documented: should reset to 0


class FakeTimer:
    def __init__(self):
        self.ticks = 0
    
    def tick(self):
        self.ticks += 1


def test_cached_none_info_misses_increment():
    """Test that misses increments correctly when cache is None and info=True.
    Bug line 670: misses += 2 instead of += 1. Documented behavior expects misses to track actual misses.
    """
    from cachetools import cached
    
    def func(x):
        return x * 2
    
    wrapper = cached(cache=None, info=True)(func)
    
    # First call - should be a miss
    result = wrapper(1)
    info = wrapper.cache_info()
    assert info[1] == 1, f"Expected misses=1, got {info[1]}"  # (hits, misses, maxsize, currsize)


def test_cached_none_info_misses_increment_second_call():
    """Test that misses increments on second call with different args.
    Bug line 670: misses += 2 instead of += 1.
    """
    from cachetools import cached
    
    def func(x):
        return x * 2
    
    wrapper = cached(cache=None, info=True)(func)
    
    # First call
    wrapper(1)
    info = wrapper.cache_info()
    
    # Second call with different arg
    wrapper(2)
    info = wrapper.cache_info()
    assert info[1] == 2, f"Expected misses=2, got {info[1]}"




def test_cached_none_info_cache_clear_after_one_call():
    """Test cache_clear after one call when cache is None and info=True.
    Bug line 675: hits = misses = 1 instead of 0.
    """
    from cachetools import cached
    
    def func(x):
        return x * 2
    
    wrapper = cached(cache=None, info=True)(func)
    
    wrapper(1)
    wrapper.cache_clear()
    info = wrapper.cache_info()
    assert info[0] == 0, f"Expected hits=0, got {info[0]}"
    assert info[1] == 0, f"Expected misses=0, got {info[1]}"


def test_cached_dict_info_hits_zero():
    """Test that hits counter increments when lock is None and info=True.
    Bug line 686: hits += 0 instead of += 1.
    """
    from cachetools import cached, LRUCache
    
    cache = LRUCache(maxsize=10)
    
    def func(x):
        return x * 2
    
    wrapper = cached(cache=cache, lock=None, info=True)(func)
    
    # First call - miss
    wrapper(1)
    info = wrapper.cache_info()
    assert info[0] == 0, f"Expected hits=0 after first call, got {info[0]}"
    
    # Second call - hit
    wrapper(1)
    info = wrapper.cache_info()
    assert info[0] == 1, f"Expected hits=1 after second call, got {info[0]}"






















