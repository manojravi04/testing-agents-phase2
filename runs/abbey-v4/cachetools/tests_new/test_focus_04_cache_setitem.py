import pytest
import cachetools

class TestCacheSetItem:
    """Tests for Cache.__setitem__ focusing on boundary cases and eviction."""

    def test_set_item_basic(self):
        """Test basic item assignment when cache is not full."""
        cache = cachetools.Cache(maxsize=3)
        cache['a'] = 1
        assert cache['a'] == 1
        assert len(cache) == 1

    def test_set_item_exactly_at_maxsize(self):
        """Test setting item when its size equals maxsize (boundary case)."""
        cache = cachetools.Cache(maxsize=1)
        cache['a'] = 1
        assert len(cache) == 1
        assert cache['a'] == 1

    def test_set_item_over_maxsize(self):
        """Test that item larger than maxsize raises ValueError."""
        cache = cachetools.Cache(maxsize=1)
        with pytest.raises(ValueError, match='value too large'):
            cache['a'] = 2

    def test_eviction_when_full(self):
        """Test that items are evicted when cache is full."""
        cache = cachetools.Cache(maxsize=2)
        cache['a'] = 1
        cache['b'] = 2
        cache['c'] = 3
        assert 'a' not in cache
        assert 'b' in cache
        assert 'c' in cache
        assert len(cache) == 2

    def test_eviction_multiple_items(self):
        """Test multiple evictions when adding large item."""
        cache = cachetools.Cache(maxsize=3)
        cache['a'] = 1
        cache['b'] = 2
        cache['c'] = 3
        cache['d'] = 1
        cache['e'] = 1
        assert 'a' not in cache
        assert 'b' not in cache
        assert 'c' in cache
        assert 'd' in cache
        assert 'e' in cache
        assert len(cache) == 3

    def test_replace_item_same_size(self):
        """Test replacing an item with same size."""
        cache = cachetools.Cache(maxsize=3)
        cache['a'] = 1
        cache['a'] = 1
        assert len(cache) == 1

    def test_replace_item_smaller_size(self):
        """Test replacing an item with smaller size."""
        cache = cachetools.Cache(maxsize=3)
        cache['a'] = 1
        cache['b'] = 2
        cache['c'] = 3
        cache['a'] = 0
        assert 'a' in cache
        assert 'b' in cache
        assert 'c' in cache
        assert len(cache) == 3

    def test_empty_value_size(self):
        """Test with empty string value (size boundary)."""
        cache = cachetools.Cache(maxsize=1)
        cache['a'] = ''
        assert len(cache) == 1
        assert cache['a'] == ''

    def test_zero_maxsize_boundary(self):
        """Test cache with maxsize=0 (should reject all items)."""
        cache = cachetools.Cache(maxsize=0)
        with pytest.raises(ValueError, match='value too large'):
            cache['a'] = 1
