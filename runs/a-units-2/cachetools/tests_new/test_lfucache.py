import pytest
from cachetools import LFUCache


class TestLFUCacheCounterOnSet:
    """Test that setting an item resets its frequency counter correctly."""
    
    def test_set_new_item_counter_is_one(self):
        """When setting a new item, its counter should be 1."""
        cache = LFUCache(maxsize=2)
        cache['a'] = 1
        assert cache._LFUCache__counter['a'] == 1
    
    
    def test_set_new_item_counter_not_negative(self):
        """When setting a new item, counter should not be negative."""
        cache = LFUCache(maxsize=2)
        cache['a'] = 1
        assert cache._LFUCache__counter['a'] >= 0
    


class TestLFUCacheCounterOnGet:
    """Test that getting an item increments its frequency counter correctly."""
    
    def test_get_item_counter_increments(self):
        """When getting an item, its counter should increment by 1."""
        cache = LFUCache(maxsize=2)
        cache['a'] = 1
        _ = cache['a']
        assert cache._LFUCache__counter['a'] == 2
    
    def test_get_item_counter_increments_from_one(self):
        """When getting an item once, its counter should be 2."""
        cache = LFUCache(maxsize=2)
        cache['a'] = 1
        _ = cache['a']
        assert cache._LFUCache__counter['a'] == 2
    
    def test_get_item_counter_increments_from_two(self):
        """When getting an item twice, its counter should be 3."""
        cache = LFUCache(maxsize=2)
        cache['a'] = 1
        _ = cache['a']
        _ = cache['a']
        assert cache._LFUCache__counter['a'] == 3


class TestLFUCacheMultipleItems:
    """Test LFU cache behavior with multiple items."""
    
    def test_set_multiple_items_counters_one(self):
        """Setting multiple new items should give each counter 1."""
        cache = LFUCache(maxsize=3)
        cache['a'] = 1
        cache['b'] = 2
        cache['c'] = 3
        assert cache._LFUCache__counter['a'] == 1
        assert cache._LFUCache__counter['b'] == 1
        assert cache._LFUCache__counter['c'] == 1
    
    def test_get_multiple_items_counters(self):
        """Getting multiple items should increment each counter."""
        cache = LFUCache(maxsize=3)
        cache['a'] = 1
        cache['b'] = 2
        _ = cache['a']
        _ = cache['b']
        assert cache._LFUCache__counter['a'] == 2
        assert cache._LFUCache__counter['b'] == 2
    
    def test_least_frequently_used_evicted(self):
        """Items with lower counter should be evicted first."""
        cache = LFUCache(maxsize=2)
        cache['a'] = 1
        cache['b'] = 2
        _ = cache['a']  # a has counter 2, b has counter 1
        cache['c'] = 3  # b should be evicted (lower counter)
        assert 'b' not in cache
        assert 'c' in cache


class TestLFUCachePopitem:
    """Test popitem returns least frequently used item."""
    
    def test_popitem_returns_least_frequent(self):
        """popitem should return item with lowest counter."""
        cache = LFUCache(maxsize=2)
        cache['a'] = 1
        cache['b'] = 2
        _ = cache['a']  # a: 2, b: 1
        key, _ = cache.popitem()
        assert key == 'b'
