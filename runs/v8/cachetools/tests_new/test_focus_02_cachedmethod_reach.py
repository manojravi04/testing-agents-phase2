import pytest
from cachetools import cachedmethod, keys

def test_cachedmethod_none_cache_multiple_calls():
    """Test that method is called each time when cache returns None.
    
    This verifies the behavior documented: when cache is None, method runs each time.
    """
    call_log = []

    class MyClass:

        def __init__(self):
            self.call_log = call_log

        @cachedmethod(lambda self: None)
        def get_value(self, x):
            call_log.append(('get', x))
            return x * 2
    obj = MyClass()
    result1 = obj.get_value(5)
    assert result1 == 10
    assert len(obj.call_log) == 1
    assert obj.call_log[0] == ('get', 5)
    result2 = obj.get_value(5)
    assert result2 == 10
    assert len(obj.call_log) == 2
    assert obj.call_log[1] == ('get', 5)
    result3 = obj.get_value(10)
    assert result3 == 20
    assert len(obj.call_log) == 3
    assert obj.call_log[2] == ('get', 10)

def test_cachedmethod_none_cache_with_lock_multiple_calls():
    """Test that method is called each time when cache returns None (with lock).
    
    This verifies the behavior documented for locked version.
    """
    call_log = []

    class MyClass:

        def __init__(self):
            self.call_log = call_log

        @cachedmethod(lambda self: None, lock=lambda self: None)
        def get_value(self, x):
            call_log.append(('get', x))
            return x * 2
    obj = MyClass()
    result1 = obj.get_value(5)
    assert result1 == 10
    assert len(obj.call_log) == 1
    result2 = obj.get_value(5)
    assert result2 == 10
    assert len(obj.call_log) == 2
    result3 = obj.get_value(10)
    assert result3 == 20
    assert len(obj.call_log) == 3

def test_cachedmethod_none_cache_with_typedkey():
    """Test cachedmethod with typed method key when cache returns None.
    
    This tests the key parameter with None cache scenario.
    """
    call_log = []

    class MyClass:

        def __init__(self):
            self.call_log = call_log

        @cachedmethod(lambda self: None, key=keys.typedmethodkey)
        def get_value(self, x):
            call_log.append(('get', x))
            return x * 2
    obj = MyClass()
    result1 = obj.get_value(5)
    assert result1 == 10
    assert len(obj.call_log) == 1
    result2 = obj.get_value(5)
    assert result2 == 10
    assert len(obj.call_log) == 2
    result3 = obj.get_value(10)
    assert result3 == 20
    assert len(obj.call_log) == 3

def test_cachedmethod_none_cache_with_kwargs():
    """Test cachedmethod with keyword arguments when cache returns None.
    
    This tests that kwargs are handled correctly when cache is None.
    """
    call_log = []

    class MyClass:

        def __init__(self):
            self.call_log = call_log

        @cachedmethod(lambda self: None)
        def get_value(self, x, y=10):
            call_log.append(('get', x, y))
            return x + y
    obj = MyClass()
    result1 = obj.get_value(5)
    assert result1 == 15
    assert len(obj.call_log) == 1
    result2 = obj.get_value(5, y=20)
    assert result2 == 25
    assert len(obj.call_log) == 2
    result3 = obj.get_value(10, y=5)
    assert result3 == 15
    assert len(obj.call_log) == 3
