import pytest
from cachetools import LRUCache, cachedmethod, keys

def test_cachedmethod_with_typedmethodkey():
    """Test that cachedmethod with typedmethodkey works correctly.
    
    This tests the key parameter with keys.typedmethodkey.
    """
    cache = LRUCache(maxsize=10)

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
    result2 = obj.get_value(5)
    assert result1 == 10
    assert result2 == 10
    assert obj.call_count == 1
    result3 = obj.get_value(10)
    assert result3 == 20
    assert obj.call_count == 2
