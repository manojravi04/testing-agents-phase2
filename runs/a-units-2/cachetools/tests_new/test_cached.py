from cachetools import cached


class FakeCache:
    """A fake cache that is not a Cache or Mapping."""
    def __getitem__(self, key):
        raise KeyError(key)
    def __setitem__(self, key, value):
        pass
    def __contains__(self, key):
        return False
    def keys(self):
        return iter([])


def test_cache_info_with_none_cache():
    """When cache is None and info=True, misses should be counted correctly.
    
    The documentation says cached counts hits and misses.
    When cache is None, each call should count as 1 miss, not 2.
    """
    @cached(cache=None, info=True)
    def func(x):
        return x
    
    func(1)
    info = func.cache_info()
    assert info.misses == 1, f"Expected misses=1, got {info.misses}"


def test_cache_clear_with_none_cache():
    """When cache is None and info=True, cache_clear should reset counters to 0.
    
    The documentation says cache_clear clears the cache.
    After clearing, hits and misses should be 0, not 1.
    """
    @cached(cache=None, info=True)
    def func(x):
        return x
    
    func(1)
    func.cache_clear()
    info = func.cache_info()
    assert info.hits == 0, f"Expected hits=0 after clear, got {info.hits}"
    assert info.misses == 0, f"Expected misses=0 after clear, got {info.misses}"


def test_cache_hit_with_none_lock():
    """When lock is None and info=True, hits should be incremented on cache hit.
    
    The documentation says cached tracks hits and misses.
    On a cache hit, hits should increment by 1, not 0.
    """
    cache = {}
    
    @cached(cache=cache, lock=None, info=True)
    def func(x):
        return x
    
    # First call - miss
    func(1)
    info = func.cache_info()
    assert info.hits == 0, f"Expected hits=0 after first call, got {info.hits}"
    assert info.misses == 1, f"Expected misses=1 after first call, got {info.misses}"
    
    # Second call - hit
    func(1)
    info = func.cache_info()
    assert info.hits == 1, f"Expected hits=1 after cache hit, got {info.hits}"
























