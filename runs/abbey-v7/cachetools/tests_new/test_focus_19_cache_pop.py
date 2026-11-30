import pytest
import cachetools

class TestCachePop:
    """Tests for Cache.pop method focusing on unchecked lines."""

    def test_pop_nonexistent_key_with_none_default(self):
        """Test that pop returns None when key doesn't exist and default is None."""
        cache = cachetools.Cache(maxsize=10)
        result = cache.pop('nonexistent', None)
        assert result is None
        assert 'nonexistent' not in cache

    def test_pop_multiple_keys_in_sequence(self):
        """Test popping multiple keys in sequence."""
        cache = cachetools.Cache(maxsize=10)
        cache['x'] = 10
        cache['y'] = 20
        cache['z'] = 30
        assert cache.pop('x') == 10
        assert 'x' not in cache
        assert cache.pop('y') == 20
        assert 'y' not in cache
        assert cache.pop('z') == 30
        assert 'z' not in cache

    def test_pop_all_keys_empty_cache(self):
        """Test that after popping all keys, cache is empty."""
        cache = cachetools.Cache(maxsize=10)
        for i in range(5):
            cache[i] = i * 10
        for i in range(5):
            assert cache.pop(i) == i * 10
        assert len(cache) == 0
        assert cache.currsize == 0

    def test_pop_with_lru_cache(self):
        """Test pop with LRU cache implementation."""
        cache = cachetools.LRUCache(maxsize=2)
        cache['a'] = 1
        cache['b'] = 2
        result = cache.pop('a')
        assert result == 1
        assert 'a' not in cache
        assert cache.currsize == 1
