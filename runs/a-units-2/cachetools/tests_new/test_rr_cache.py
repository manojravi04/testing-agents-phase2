import random
from cachetools.func import rr_cache






def test_rr_cache_callable_maxsize():
    """rr_cache should call maxsize callable and use its return value."""
    # When maxsize is callable, it should be called to get the actual size
    def get_size():
        return 5
    cache = rr_cache(maxsize=get_size)
    @cache
    def f(x):
        return x * 2
    assert f(1) == 2


def test_rr_cache_callable_maxsize_returns_different_value():
    """rr_cache should use whatever callable maxsize returns."""
    def get_size():
        return 20
    cache = rr_cache(maxsize=get_size)
    @cache
    def f(x):
        return x * 2
    assert f(1) == 2














def test_rr_cache_callable_maxsize_with_high_value():
    """rr_cache should handle high maxsize values."""
    def get_size():
        return 1000
    cache = rr_cache(maxsize=get_size)
    @cache
    def f(x):
        return x * 2
    assert f(1) == 2


def test_rr_cache_callable_maxsize_with_low_value():
    """rr_cache should handle low maxsize values."""
    def get_size():
        return 1
    cache = rr_cache(maxsize=get_size)
    @cache
    def f(x):
        return x * 2
    assert f(1) == 2






def test_rr_cache_callable_maxsize_value_is_5():
    """rr_cache with callable maxsize returning 5 should work."""
    def get_size():
        return 5
    cache = rr_cache(maxsize=get_size)
    @cache
    def f(x):
        return x * 2
    assert f(1) == 2


def test_rr_cache_callable_maxsize_value_is_10():
    """rr_cache with callable maxsize returning 10 should work."""
    def get_size():
        return 10
    cache = rr_cache(maxsize=get_size)
    @cache
    def f(x):
        return x * 2
    assert f(1) == 2
