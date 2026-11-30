import pytest
from cachetools import MRUCache
import warnings


class TestMRUCacheUpdateEvictionOrder:
    """Test that MRUCache evicts the least recently used item, not the most recently used."""

    def test_eviction_removes_oldest_when_accessing_middle(self):
        """When accessing a middle item, the oldest item should be evicted."""
        with warnings.catch_warnings(record=True):
            warnings.simplefilter("always")
            cache = MRUCache(maxsize=3)
        
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        
        # Access middle item - should move it to MRU position
        _ = cache[2]
        
        # Add new item - should evict the least recently used (item 1)
        cache[4] = 4
        
        assert 1 not in cache
        assert 2 in cache
        assert 3 in cache
        assert 4 in cache

    def test_access_moves_item_to_most_recently_used(self):
        """Accessing an item should move it to the most recently used position."""
        with warnings.catch_warnings(record=True):
            warnings.simplefilter("always")
            cache = MRUCache(maxsize=2)
        
        cache[1] = 1
        cache[2] = 2
        
        # Access item 1 - should become MRU
        _ = cache[1]
        
        # Add new item - should evict item 2 (now LRU)
        cache[3] = 3
        
        assert 1 in cache
        assert 2 not in cache
        assert 3 in cache


class TestMRUCacheUpdateNewKey:
    """Test that adding a new key to a full cache evicts the LRU item."""

    def test_add_to_full_cache_evicts_lru(self):
        """When cache is full, adding new key evicts least recently used."""
        with warnings.catch_warnings(record=True):
            warnings.simplefilter("always")
            cache = MRUCache(maxsize=2)
        
        cache[1] = 1
        cache[2] = 2
        
        # Add new key - should evict item 1 (LRU)
        cache[3] = 3
        
        assert 1 not in cache
        assert 2 in cache
        assert 3 in cache
        assert len(cache) == 2

    def test_add_second_item_to_full_cache(self):
        """Adding second item after first access should evict first."""
        with warnings.catch_warnings(record=True):
            warnings.simplefilter("always")
            cache = MRUCache(maxsize=1)
        
        cache[1] = 1
        
        # Add second item - should evict item 1
        cache[2] = 2
        
        assert 1 not in cache
        assert 2 in cache


class TestMRUCacheUpdateEmptyCache:
    """Test behavior when cache is empty or has one item."""

    def test_add_first_item_to_empty_cache(self):
        """First item added to empty cache should be stored."""
        with warnings.catch_warnings(record=True):
            warnings.simplefilter("always")
            cache = MRUCache(maxsize=2)
        
        cache[1] = 1
        
        assert 1 in cache
        assert len(cache) == 1

    def test_access_only_item_in_cache(self):
        """Accessing the only item in cache should keep it."""
        with warnings.catch_warnings(record=True):
            warnings.simplefilter("always")
            cache = MRUCache(maxsize=2)
        
        cache[1] = 1
        
        # Access the only item
        _ = cache[1]
        
        assert 1 in cache
        assert len(cache) == 1


class TestMRUCacheUpdateSizeBoundary:
    """Test behavior at various cache sizes."""

    def test_cache_size_1(self):
        """Cache with maxsize=1 should always evict on new addition."""
        with warnings.catch_warnings(record=True):
            warnings.simplefilter("always")
            cache = MRUCache(maxsize=1)
        
        cache[1] = 1
        cache[2] = 2
        
        assert 1 not in cache
        assert 2 in cache
        assert len(cache) == 1

    def test_cache_size_2(self):
        """Cache with maxsize=2 should evict LRU item."""
        with warnings.catch_warnings(record=True):
            warnings.simplefilter("always")
            cache = MRUCache(maxsize=2)
        
        cache[1] = 1
        cache[2] = 2
        
        # Access item 2 to make it MRU
        _ = cache[2]
        
        # Add new item - should evict item 1
        cache[3] = 3
        
        assert 1 not in cache
        assert 2 in cache
        assert 3 in cache

    def test_cache_size_3(self):
        """Cache with maxsize=3 should work correctly."""
        with warnings.catch_warnings(record=True):
            warnings.simplefilter("always")
            cache = MRUCache(maxsize=3)
        
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        
        # Access item 2
        _ = cache[2]
        
        # Add new item - should evict item 1 (LRU)
        cache[4] = 4
        
        assert 1 not in cache
        assert 2 in cache
        assert 3 in cache
        assert 4 in cache
        assert len(cache) == 3


class TestMRUCacheUpdateMultipleAccesses:
    """Test behavior after multiple accesses."""

    def test_multiple_accesses_updates_order(self):
        """Multiple accesses should update the recency order correctly."""
        with warnings.catch_warnings(record=True):
            warnings.simplefilter("always")
            cache = MRUCache(maxsize=3)
        
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        
        # Access items in different order
        _ = cache[3]
        _ = cache[1]
        _ = cache[2]
        
        # Now item 3 should be LRU (not accessed recently)
        # Add new item - should evict item 3
        cache[4] = 4
        
        assert 3 not in cache
        assert 1 in cache
        assert 2 in cache
        assert 4 in cache

    def test_access_lru_item_makes_it_mru(self):
        """Accessing the LRU item should make it the new MRU."""
        with warnings.catch_warnings(record=True):
            warnings.simplefilter("always")
            cache = MRUCache(maxsize=2)
        
        cache[1] = 1
        cache[2] = 2
        
        # Access item 1 (currently LRU)
        _ = cache[1]
        
        # Add new item - should evict item 2 (now LRU)
        cache[3] = 3
        
        assert 1 in cache
        assert 2 not in cache
        assert 3 in cache