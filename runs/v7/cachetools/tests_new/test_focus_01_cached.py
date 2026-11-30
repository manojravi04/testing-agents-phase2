import pytest
import cachetools
import cachetools.keys

def test_cache_dict_with_info_true():
    """Test that info=True works with dict cache.
    
    This tests the getinfo() function for dict caches.
    """

    @cachetools.cached(cache={}, info=True)
    def func(x):
        return x * 2
    func(1)
    func(2)
    func(1)
    info = func.cache_info()
    assert isinstance(info, cachetools._CacheInfo)
    assert info.currsize == 2

def test_cache_none_info_true_cache_info():
    """Test that cache_info() works when cache is None and info=True.
    
    This tests the getinfo() function for None cache.
    """

    @cachetools.cached(cache=None, info=True)
    def func(x):
        return x * 2
    func(1)
    func(2)
    func(3)
    info = func.cache_info()
    assert isinstance(info, cachetools._CacheInfo)
    assert info.maxsize == 0
    assert info.currsize == 1
