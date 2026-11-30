import pytest
from cachetools import LRUCache, cachedmethod, keys

def test_cachedmethod_with_typedmethodkey():
    """Test that cachedmethod works with typedmethodkey.
    
    This tests the key parameter functionality.
    """
    cache = LRUCache(maxsize=2)

    class MyClass:

        def __init__(self, cache):
            self.cache = cache
            self.call_count = 0

        @cachedmethod(lambda self: self.cache, key=keys.typedmethodkey)
        def get_value(self, x):
            self.call_count += 1
            return x * 2
    obj = MyClass(cache)
    result1 = obj.get_value(5)
    assert result1 == 10
    assert obj.call_count == 1
    result2 = obj.get_value(5)
    assert result2 == 10
    assert obj.call_count == 1
    result3 = obj.get_value(10)
    assert result3 == 20
    assert obj.call_count == 2

def test_cachedmethod_with_none_cache_multiple_calls():
    """Test multiple calls with None cache.
    
    Each call should execute the method since cache is None.
    """

    class MyClass:

        def __init__(self):
            self.call_count = 0

        @cachedmethod(lambda self: None)
        def get_value(self, x):
            self.call_count += 1
            return x * 2
    obj = MyClass()
    obj.get_value(1)
    obj.get_value(2)
    obj.get_value(3)
    obj.get_value(1)
    assert obj.call_count == 4
    assert obj.get_value(1) == 2
    assert obj.call_count == 5
