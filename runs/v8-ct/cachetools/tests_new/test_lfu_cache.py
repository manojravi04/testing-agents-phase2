# Bug detection plan:
# line 61: callable(maxsize) path uses LFUCache(127) but passes 128 to _cache
# Expected: LFUCache should be created with maxsize=128 (per docs)
# Tests check: default maxsize is 128, bare decorator uses 128, explicit maxsize works

import cachetools
from cachetools.func import lfu_cache


def test_default_maxsize_is_128():
    """lfu_cache with no arguments should use maxsize=128."""
    @lfu_cache
    def f(x):
        return x
    cache = f.cache
    assert cache.maxsize == 128, f"Expected maxsize=128, got {cache.maxsize}"














