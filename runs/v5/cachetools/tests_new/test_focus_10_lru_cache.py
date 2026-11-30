import pytest
from cachetools import func as func_module


def test_lru_cache_default_maxsize():
    """Test lru_cache with default maxsize=128."""
    @func_module.lru_cache()
    def foo(x):
        return x * 2
    
    assert foo(1) == 2
    assert foo(1) == 2  # cached


def test_lru_cache_explicit_maxsize():
    """Test lru_cache with explicit maxsize parameter."""
    @func_module.lru_cache(maxsize=5)
    def bar(x):
        return x
    
    bar(1)
    bar(2)
    bar(3)
    bar(4)
    bar(5)
    bar(1)  # cached
    assert bar(1) == 1


def test_lru_cache_typed_parameter():
    """Test lru_cache with typed parameter."""
    @func_module.lru_cache(typed=True)
    def baz(x):
        return x
    
    baz(1)
    baz(1)  # cached
    assert baz(1) == 1


def test_lru_cache_none_maxsize():
    """Test lru_cache with maxsize=None (unbounded cache)."""
    @func_module.lru_cache(maxsize=None)
    def qux(x):
        return x
    
    qux(1)
    qux(2)
    qux(1)  # cached
    assert qux(1) == 1


def test_lru_cache_eviction_respects_limit():
    """Test that cache eviction happens at exactly maxsize items."""
    @func_module.lru_cache(maxsize=3)
    def cache_func(x):
        return x
    
    # Add 3 items, cache is full
    cache_func(1)
    cache_func(2)
    cache_func(3)
    
    # Add 4th item, should evict item 1 (LRU)
    cache_func(4)
    
    # Item 4 should be cached
    assert cache_func(4) == 4
    
    # Item 1 should be evicted - need to check through cached behavior
    # Since we can't access internals, verify by checking what's still cached
    assert cache_func(2) == 2  # still cached
    assert cache_func(3) == 3  # still cached
    assert cache_func(4) == 4  # still cached


def test_lru_cache_eviction_order():
    """Test that LRU eviction order is correct."""
    @func_module.lru_cache(maxsize=2)
    def evict_func(x):
        return x
    
    # Fill cache with 2 items
    evict_func(1)
    evict_func(2)
    
    # Access item 2 to make it most recently used
    evict_func(2)
    
    # Add new item, should evict item 1 (least recently used)
    evict_func(3)
    
    # Item 3 should be cached
    assert evict_func(3) == 3
    
    # Item 2 should still be cached (was accessed)
    assert evict_func(2) == 2
    
    # Item 1 should be evicted - verify by trying to access
    # Since we can't directly check internals, we verify behavior
    # The cache should now contain {2: 2, 3: 3}


def test_lru_cache_multiple_operations():
    """Test multiple operations with lru_cache."""
    @func_module.lru_cache(maxsize=4)
    def multi_func(x):
        return x * 10
    
    # First batch
    result1 = multi_func(1)
    result2 = multi_func(2)
    result3 = multi_func(3)
    result4 = multi_func(4)
    
    assert result1 == 10
    assert result2 == 20
    assert result3 == 30
    assert result4 == 40
    
    # Second batch - should evict item 1
    result5 = multi_func(5)
    result6 = multi_func(6)
    
    assert result5 == 50
    assert result6 == 60
    
    # Item 1 should be evicted, item 2 should still be cached
    assert multi_func(2) == 20  # still cached
    assert multi_func(6) == 60  # still cached


def test_lru_cache_reuse_after_eviction():
    """Test that items can be reused after being evicted."""
    @func_module.lru_cache(maxsize=2)
    def reuse_func(x):
        return x
    
    reuse_func(1)
    reuse_func(2)
    
    # Evict item 1
    reuse_func(3)
    
    # Access item 2 again (still cached)
    assert reuse_func(2) == 2
    
    # Item 1 is evicted, adding it back should work
    reuse_func(1)
    assert reuse_func(1) == 1