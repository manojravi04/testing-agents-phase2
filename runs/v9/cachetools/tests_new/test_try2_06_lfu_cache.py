import pytest
from cachetools.func import lfu_cache

def test_default_maxsize_is_128():
    """Test that default maxsize is exactly 128 as documented."""
    call_count = [0]

    @lfu_cache()
    def f(x):
        call_count[0] += 1
        return x
    for i in range(200):
        f(i)
    assert len(f.cache) == 128

def test_lfu_cache_clear_removes_all_entries():
    """Test that clear removes all cached entries."""
    call_count = [0]

    @lfu_cache(maxsize=5)
    def f(x):
        call_count[0] += 1
        return x
    for i in range(10):
        f(i)
    f.cache.clear()
    assert len(f.cache) == 0
    f(1)
    f(2)
    assert call_count[0] == 12

def test_lfu_cache_miss_raises_keyerror():
    """Test that accessing missing key raises KeyError."""
    call_count = [0]

    @lfu_cache(maxsize=3)
    def f(x):
        call_count[0] += 1
        return x
    f(1)
    f(2)
    f(3)
    with pytest.raises(KeyError):
        f.cache[999]
    f(4)
    assert call_count[0] == 4
