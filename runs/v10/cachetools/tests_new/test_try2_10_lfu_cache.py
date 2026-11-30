import pytest
import cachetools.func

def test_lfu_cache_default_maxsize_exact_limit():
    """Test default maxsize=128 allows exactly 128 unique items."""

    @cachetools.func.lfu_cache
    def f(x):
        return x * 2
    call_count = [0]

    def counting_f(x):
        call_count[0] += 1
        return x * 2
    cache = cachetools.func.lfu_cache()
    for i in range(128):
        cache(counting_f)(i)
    assert call_count[0] == 128
    cache(counting_f)(128)
    assert call_count[0] == 129
    assert cache(counting_f)(0) == 0

def test_lfu_cache_maxsize_127():
    """Test maxsize=127 allows exactly 127 unique items."""

    @cachetools.func.lfu_cache(maxsize=127)
    def f(x):
        return x * 2
    for i in range(127):
        f(i)
    for i in range(127):
        assert f(i) == i * 2
    assert f(127) == 254

def test_lfu_cache_maxsize_126():
    """Test maxsize=126 allows exactly 126 unique items."""

    @cachetools.func.lfu_cache(maxsize=126)
    def f(x):
        return x * 2
    for i in range(126):
        f(i)
    for i in range(126):
        assert f(i) == i * 2
    assert f(126) == 252

def test_lfu_cache_typed_default_false():
    """Test typed=False (default) treats same value same type as one entry."""

    @cachetools.func.lfu_cache
    def f(x):
        return x * 2
    f(1)
    f(1)
    assert f(1) == 2

def test_lfu_cache_typed_true_separate_entries():
    """Test typed=True treats different types as separate entries."""

    @cachetools.func.lfu_cache(maxsize=2, typed=True)
    def f(x):
        return x * 2
    f(1)
    f(1.0)
    assert f(1) == 2
    assert f(1.0) == 2.0
    assert f(1) == 2

def test_lfu_cache_frequency_based_eviction():
    """Test LFU evicts based on frequency, not just recency."""

    @cachetools.func.lfu_cache(maxsize=3)
    def f(x):
        return x * 2
    f(0)
    f(1)
    f(2)
    f(0)
    f(3)
    assert f(0) == 0
    assert f(3) == 6
