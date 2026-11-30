# Bug plan:
# line 106: _cache(RRCache(129, choice), 128, typed)(maxsize) when callable(maxsize)
#           should use maxsize instead of hardcoded 129/128
#           Test by calling rr_cache with a callable and checking the actual maxsize via cache.cache.maxsize

from cachetools.func import rr_cache


class Timer:
    def __init__(self):
        self._time = 0

    def tick(self):
        self._time += 1

    def __call__(self, *args, **kwargs):
        return self._time


def dummy_func(x):
    return x * 2


class TestRRCacheDefaults:
    def test_default_maxsize_is_128(self):
        """rr_cache with no arguments should have maxsize=128"""
        cache = rr_cache(dummy_func)
        assert cache.cache.maxsize == 128












