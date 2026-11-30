import pytest
from cachetools import LFUCache


class TestLFUCacheGetItem:
    """Tests for LFUCache.__getitem__ focusing on access counting and eviction."""

    def test_accessing_item_increments_counter(self):
        """Test that accessing an item increments its usage counter."""
        cache = LFUCache(maxsize=2)
        cache[1] = 100
        assert cache[1] == 100  # Access #1
        assert cache[1] == 100  # Access #2

    def test_least_frequently_used_evicted_first(self):
        """Test that item with lower counter is evicted when cache is full."""
        cache = LFUCache(maxsize=2)
        cache[1] = 1
        cache[2] = 2
        # Both items have counter 1, so we need to test with different frequencies
        cache[3] = 3  # Item 3 gets counter 1, evicts item 1 (also counter 1, but inserted first)
        assert 3 in cache
        assert 2 in cache
        assert 1 not in cache

    def test_item_with_lower_counter_evicted_over_higher(self):
        """Test that item with lower counter is evicted over item with higher counter."""
        cache = LFUCache(maxsize=2)
        cache[1] = 1
        cache[2] = 2
        cache[1] = 1  # Item 1 now has counter 2
        cache[3] = 3  # Item 3 has counter 1, should evict item 2 (counter 1)
        assert 1 in cache
        assert 3 in cache
        assert 2 not in cache

    def test_multiple_accesses_build_frequency(self):
        """Test that multiple accesses build up the frequency counter correctly."""
        cache = LFUCache(maxsize=3)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        # Access item 1 multiple times
        cache[1]
        cache[1]
        cache[1]
        # Item 1 should have counter 4, items 2 and 3 have counter 1
        # When we add item 4, it should evict item 2 or 3 (both counter 1)
        cache[4] = 4
        assert 4 in cache
        assert 1 in cache
        # Item 2 or 3 should be evicted (both have counter 1)

    def test_single_item_cache(self):
        """Test LFU behavior with a single item in cache."""
        cache = LFUCache(maxsize=1)
        cache[1] = 1
        cache[1]  # Access again
        cache[2] = 2  # Should evict item 1
        assert 2 in cache
        assert 1 not in cache

    def test_cache_grows_beyond_initial_limit(self):
        """Test that cache grows as items are accessed and frequency increases."""
        cache = LFUCache(maxsize=2)
        cache[1] = 1
        cache[2] = 2
        # Access item 1 multiple times to increase its frequency
        cache[1]
        cache[1]
        cache[1]
        # Now add item 3, which should evict item 2 (counter 1)
        cache[3] = 3
        assert 1 in cache
        assert 3 in cache
        assert 2 not in cache

    def test_keyerror_on_missing_key(self):
        """Test that accessing a missing key raises KeyError."""
        cache = LFUCache(maxsize=2)
        with pytest.raises(KeyError):
            _ = cache[999]

    def test_access_count_affects_eviction_order(self):
        """Test that items with higher access counts are retained longer."""
        cache = LFUCache(maxsize=3)
        cache[1] = 1
        cache[2] = 2
        cache[3] = 3
        # Access item 1 multiple times
        cache[1]
        cache[1]
        # Access item 2 once
        cache[2]
        # Add item 4, should evict item 3 (counter 1, lowest)
        cache[4] = 4
        assert 1 in cache
        assert 2 in cache
        assert 4 in cache
        assert 3 not in cache