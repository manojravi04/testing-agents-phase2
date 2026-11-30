import pytest
from cachetools import cached, LRUCache
from cachetools.keys import hashkey


def test_cache_none_info_true():
    """Test cached with cache=None and info=True - tracks misses without caching."""
    # When cache is None and info=True, each call increments misses by 2
    # (one for the KeyError, one for the function call)
    @cached(cache=None, info=True)
    def my_func(x):
        return x * 2

    result1 = my_func(1)
    assert result1 == 2

    result2 = my_func(1)
    assert result2 == 2

    result3 = my_func(2)
    assert result3 == 4

    # Each call increments misses by 2, so 3 calls = 6 total
    info = my_func.cache_info()
    assert info.misses == 6


def test_cache_none_info_true_cache_clear():
    """Test cache_clear() with cache=None and info=True."""
    @cached(cache=None, info=True)
    def my_func(x):
        return x * 2

    # Call the function to set up hits and misses
    my_func(1)
    my_func(2)

    # cache_clear() with cache=None sets hits = misses = 1
    my_func.cache_clear()
    info = my_func.cache_info()
    assert info.hits == 1
    assert info.misses == 1


def test_cache_mapping_info_true():
    """Test cached with a Mapping cache and info=True."""
    cache = {}
    
    @cached(cache=cache, info=True)
    def my_func(x):
        return x * 2

    # First call - misses, then stores
    result1 = my_func(1)
    assert result1 == 2
    assert len(cache) == 1

    # Second call - hit
    result2 = my_func(1)
    assert result2 == 2
    assert len(cache) == 1

    # Third call - miss with different key
    result3 = my_func(2)
    assert result3 == 4
    assert len(cache) == 2

    info = my_func.cache_info()
    # 1 miss (first call), 1 hit (second call), 1 miss (third call)
    assert info.misses == 2
    assert info.hits == 1


def test_cache_mapping_info_true_cache_clear():
    """Test cache_clear() with Mapping cache and info=True."""
    cache = {}
    
    @cached(cache=cache, info=True)
    def my_func(x):
        return x * 2

    # Make some calls
    my_func(1)
    my_func(2)
    my_func(1)  # hit

    # cache_clear() should reset hits and misses to 0
    my_func.cache_clear()
    info = my_func.cache_info()
    assert info.hits == 0
    assert info.misses == 0
    assert len(cache) == 0


def test_cache_lru_info_true():
    """Test cached with LRUCache and info=True."""
    cache = LRUCache(maxsize=2)
    
    @cached(cache=cache, info=True)
    def my_func(x):
        return x * 2

    # First call - miss
    result1 = my_func(1)
    assert result1 == 2
    assert len(cache) == 1

    # Second call - miss
    result2 = my_func(2)
    assert result2 == 4
    assert len(cache) == 2

    # Third call - hit
    result3 = my_func(1)
    assert result3 == 2
    assert len(cache) == 2

    info = my_func.cache_info()
    assert info.misses == 2
    assert info.hits == 1


def test_cache_lru_info_true_cache_clear():
    """Test cache_clear() with LRUCache and info=True."""
    cache = LRUCache(maxsize=2)
    
    @cached(cache=cache, info=True)
    def my_func(x):
        return x * 2

    # Make some calls
    my_func(1)
    my_func(2)
    my_func(1)  # hit

    # cache_clear() should reset hits and misses to 0
    my_func.cache_clear()
    info = my_func.cache_info()
    assert info.hits == 0
    assert info.misses == 0


def test_cache_info_none_lock():
    """Test cached with cache=None, info=True, and lock=None."""
    # When cache is None and lock is None and info is True
    # Each call increments misses by 2
    @cached(cache=None, lock=None, info=True)
    def my_func(x):
        return x * 2

    my_func(1)
    my_func(2)
    my_func(3)

    info = my_func.cache_info()
    # 3 calls, each adds 2 to misses
    assert info.misses == 6
    assert info.hits == 0


def test_cache_info_lock_none():
    """Test cached with lock=None, info=True (uses a real cache)."""
    cache = {}
    
    @cached(cache=cache, lock=None, info=True)
    def my_func(x):
        return x * 2

    # First call - miss
    result1 = my_func(1)
    assert result1 == 2
    assert len(cache) == 1

    # Second call - hit
    result2 = my_func(1)
    assert result2 == 2
    assert len(cache) == 1

    # Third call - miss
    result3 = my_func(2)
    assert result3 == 4
    assert len(cache) == 2

    info = my_func.cache_info()
    # 2 misses, 1 hit
    assert info.misses == 2
    assert info.hits == 1


def test_cache_info_lock_true():
    """Test cached with lock=True, info=True."""
    import threading
    lock = threading.Lock()
    cache = {}
    
    @cached(cache=cache, lock=lock, info=True)
    def my_func(x):
        return x * 2

    # First call - miss
    result1 = my_func(1)
    assert result1 == 2
    assert len(cache) == 1

    # Second call - hit
    result2 = my_func(1)
    assert result2 == 2
    assert len(cache) == 1

    # Third call - miss
    result3 = my_func(2)
    assert result3 == 4
    assert len(cache) == 2

    info = my_func.cache_info()
    # 2 misses, 1 hit
    assert info.misses == 2
    assert info.hits == 1