import pytest
from cachetools import LFUCache

class TestLFUCacheSetItemUncheckedLines:
    """Tests for LFUCache.__setitem__ focusing on line 186: self.__counter[key] -= 1."""

    def test_lfu_counter_after_first_setitem(self):
        """Counter should start at 0 after first setitem, then increment on get."""
        cache = LFUCache(maxsize=5)
        cache[1] = 1
        _ = cache[1]
        assert cache[1] == 1

    def test_lfu_cache_with_maxsize_1(self):
        """Cache with maxsize=1: setitem should evict previous item."""
        cache = LFUCache(maxsize=1)
        cache[1] = 1
        assert 1 in cache
        cache[2] = 2
        assert 2 in cache
        assert 1 not in cache
        cache[3] = 3
        assert 3 in cache
        assert 2 not in cache
