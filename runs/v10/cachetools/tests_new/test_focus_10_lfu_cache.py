import pytest
import cachetools.func

def test_lfu_cache_maxsize_0():
    """Test maxsize=0 disables caching."""

    @cachetools.func.lfu_cache(maxsize=0)
    def f(x):
        return x * 2
    call_count = [0]

    def counting_f(x):
        call_count[0] += 1
        return x * 2
    cache = cachetools.func.lfu_cache(maxsize=0)
    result = cache(counting_f)(1)
    assert result == 2
    assert call_count[0] == 1
    result = cache(counting_f)(1)
    assert result == 2
    assert call_count[0] == 2

def test_lfu_cache_maxsize_1():
    """Test maxsize=1 with LFU eviction."""

    @cachetools.func.lfu_cache(maxsize=1)
    def f(x):
        return x * 2
    f(1)
    f(2)
    assert f(2) == 4
    assert f(1) == 2

def test_lfu_cache_maxsize_129():
    """Test maxsize=129 (just past boundary)."""

    @cachetools.func.lfu_cache(maxsize=129)
    def f(x):
        return x * 2
    for i in range(129):
        f(i)
    for i in range(129):
        assert f(i) == i * 2

def test_lfu_cache_typed_true():
    """Test typed=True parameter."""

    @cachetools.func.lfu_cache(maxsize=2, typed=True)
    def f(x):
        return x * 2
    f(1)
    f(1.0)
    assert f(1) == 2
    assert f(1.0) == 2.0

def test_lfu_cache_lfu_eviction():
    """Test that LFU correctly evicts least frequently used."""

    @cachetools.func.lfu_cache(maxsize=3)
    def f(x):
        return x * 2
    f(1)
    f(2)
    f(3)
    f(1)
    f(2)
    f(4)
    f(5)
    assert f(1) == 2
    assert f(2) == 4
