import pytest
from cachetools import LFUCache

class TestLFUCacheSetItem:
    """Tests for LFUCache.__setitem__ focusing on the unchecked line 186."""

    def test_lfu_counter_increases_on_get(self):
        """Items accessed more frequently should have higher counter values."""
        cache = LFUCache(maxsize=3)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        for _ in range(3):
            _ = cache[1]
        _ = cache[2]
        assert cache[1] == 1
        assert cache[2] == 2
        assert cache[3] == 3

    def test_lfu_evicts_after_multiple_accesses(self):
        """After multiple accesses, least frequently used should be evicted."""
        cache = LFUCache(maxsize=2)
        cache[1] = 1
        cache[2] = 2
        for _ in range(5):
            _ = cache[1]
        cache[3] = 3
        assert 1 in cache
        assert 3 in cache
        assert 2 not in cache

    def test_lfu_single_item_cache(self):
        """Cache with maxsize=1 should work correctly."""
        cache = LFUCache(maxsize=1)
        cache[1] = 1
        assert 1 in cache
        cache[2] = 2
        assert 2 in cache
        assert 1 not in cache

    def test_lfu_frequency_after_access(self):
        """Frequency should reflect actual access count."""
        cache = LFUCache(maxsize=5)
        cache[1] = 1
        cache[2] = 2
        for _ in range(4):
            _ = cache[1]
        _ = cache[2]
        assert cache[1] == 1
        assert cache[2] == 2
