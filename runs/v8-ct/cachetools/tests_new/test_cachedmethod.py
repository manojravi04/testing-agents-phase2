"""
Tests for cachedmethod decorator.

# line 823: reached by wrapper when lock is None and cache(self) returns None; documented: should call method directly
# line 848: reached by wrapper when lock is not None and cache(self) returns None; documented: should call method directly
"""

from cachetools import cachedmethod, LRUCache


class TestCachedMethodNoneCache:
    """Test that cachedmethod works when cache function returns None."""


    def test_none_cache_clear_exists(self):
        """When cache() returns None, clear() should exist.
        (line 848: if c is None: clear() should be called)
        """
        class TestClass:
            def __init__(self):
                self.call_count = 0

            @cachedmethod(lambda self: None)
            def get_value(self, x):
                self.call_count += 1
                return x * 2

        obj = TestClass()
        assert hasattr(obj.get_value, 'cache_clear')
        obj.get_value.cache_clear(obj)









