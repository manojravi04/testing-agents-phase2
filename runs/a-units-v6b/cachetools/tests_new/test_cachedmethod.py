"""
Test plan for cachedmethod bugs:
- line 823: if c is None: should be if c is not None: in wrapper (no existing test runs this)
- line 848: if c is None: should be if c is not None: in clear (no existing test runs this)

The bug: when cache(self) returns None, the wrapper should call the method directly (correct),
but the clear method tries to call c.clear() when c is None, which will fail.
The condition should be "if c is not None:" to only clear when cache exists.
"""

from cachetools import cachedmethod, LRUCache




class TestCachedMethodWithValidCache:
    """Tests for cachedmethod with a valid cache"""


    def test_cache_returns_cache_clear_works(self):
        """When cache returns a cache object, clear should work (line 848)"""
        cache_obj = LRUCache(maxsize=10)
        
        def cache(self):
            return cache_obj
        
        @cachedmethod(cache)
        def get(self, value):
            return value
        
        obj = type('Obj', (), {'get': get})()
        obj.get(1)
        obj.get(2)
        
        # Clear should work when cache is not None
        obj.get.cache_clear(obj)
        assert len(cache_obj) == 0










class TestCachedMethodClear:
    """Tests for clear operation"""

    def test_clear_resets_cache(self):
        """Clear should reset the cache"""
        cache_obj = LRUCache(maxsize=10)
        
        def cache(self):
            return cache_obj
        
        @cachedmethod(cache)
        def get(self, value):
            return value
        
        obj = type('Obj', (), {'get': get})()
        obj.get(1)
        obj.get(2)
        
        assert len(cache_obj) == 2
        
        obj.get.cache_clear(obj)
        assert len(cache_obj) == 0








