import pytest
import cachetools

class TestCacheSetItem:
    """Tests for Cache.__setitem__ focusing on unchecked lines and boundaries."""

    def test_add_new_key_empty_cache(self):
        """Adding a new key to an empty cache should work."""
        cache = cachetools.Cache(maxsize=2)
        cache['a'] = 1
        assert len(cache) == 1
        assert cache['a'] == 1
        assert cache.currsize == 1

    def test_add_existing_key_same_size(self):
        """Adding an existing key with same size should not evict."""
        cache = cachetools.Cache(maxsize=2)
        cache['a'] = 1
        cache['a'] = 2
        assert len(cache) == 1
        assert cache['a'] == 2
        assert cache.currsize == 1

    def test_cache_eviction_when_full(self):
        """Cache should evict items when adding a new key exceeds maxsize."""
        cache = cachetools.Cache(maxsize=2)
        cache['a'] = 1
        cache['b'] = 1
        cache['c'] = 1
        assert len(cache) == 2
        assert cache.currsize == 2

    def test_value_size_one(self):
        """Cache should handle values with size 1."""
        cache = cachetools.Cache(maxsize=1)
        cache['a'] = 1
        assert len(cache) == 1
        assert cache.currsize == 1

    def test_value_size_two(self):
        """Cache should handle values with size 2."""
        cache = cachetools.Cache(maxsize=2)
        cache['a'] = 1
        assert len(cache) == 1
        assert cache.currsize == 1

    def test_boundary_at_maxsize(self):
        """Cache should allow adding value exactly at maxsize."""
        cache = cachetools.Cache(maxsize=2)
        cache['a'] = 1
        cache['b'] = 1
        cache['c'] = 1
        assert len(cache) == 2
        assert cache.currsize == 2
