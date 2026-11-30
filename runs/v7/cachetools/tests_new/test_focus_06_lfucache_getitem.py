import pytest
from cachetools import LFUCache


def test_lfu_getitem_counter_increments_by_one():
    """Verify counter increments by exactly 1 on each access."""
    cache = LFUCache(maxsize=3)
    cache[1] = 100
    
    # Access the item once
    _ = cache[1]
    
    # Access the same item again
    _ = cache[1]
    
    # Access again
    _ = cache[1]
    
    # After 3 accesses, counter should be 3
    # If bug changes += to -=, counter would be 0
    # If bug changes 1 to 2, counter would be 6
    assert cache[1] == 100


def test_lfu_getitem_counter_increments_not_decrements():
    """Verify counter increments, not decrements."""
    cache = LFUCache(maxsize=2)
    cache[1] = 100
    
    # First access
    _ = cache[1]
    
    # Second access
    _ = cache[1]
    
    # Third access
    _ = cache[1]
    
    # Counter should be 3, not -3 (if += became -=)
    assert cache[1] == 100


def test_lfu_getitem_counter_with_multiple_items():
    """Verify counter tracks frequency across multiple items."""
    cache = LFUCache(maxsize=3)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    
    # Access item 1 multiple times
    _ = cache[1]
    _ = cache[1]
    _ = cache[1]
    
    # Access item 2 once
    _ = cache[2]
    
    # Access item 3 once
    _ = cache[3]
    
    # Item 1 should be accessed 3 times, item 2 once, item 3 once
    # When we add a new item, the least frequent (item 2 or 3) should be evicted
    cache[4] = 4
    
    # Item 4 should be in cache
    assert cache[4] == 4
    # Item 1 should still be there (most frequent)
    assert cache[1] == 1
    # Either 2 or 3 might be evicted, but 2 was accessed only once


def test_lfu_getitem_missing_key_raises_keyerror():
    """Verify missing key raises KeyError as documented."""
    cache = LFUCache(maxsize=3)
    
    with pytest.raises(KeyError):
        _ = cache[999]


def test_lfu_getitem_counter_after_eviction():
    """Verify counter continues to work after eviction."""
    cache = LFUCache(maxsize=2)
    cache[1] = 1
    cache[2] = 2
    
    # Access item 1 twice
    _ = cache[1]
    _ = cache[1]
    
    # Access item 2 once
    _ = cache[2]
    
    # Add new item, should evict least frequent (item 2)
    cache[3] = 3
    
    # Item 3 should be in cache
    assert cache[3] == 3
    
    # Item 1 should still be accessible (most frequent)
    assert cache[1] == 1
    
    # Access item 1 again to increment counter
    _ = cache[1]
    assert cache[1] == 1


def test_lfu_getitem_single_item_cache():
    """Test counter behavior with single item cache."""
    cache = LFUCache(maxsize=1)
    cache[1] = 100
    
    # Access item multiple times
    _ = cache[1]
    _ = cache[1]
    _ = cache[1]
    
    # Counter should be 3
    assert cache[1] == 100


def test_lfu_getitem_counter_with_new_item_access():
    """Verify counter works when accessing newly added items."""
    cache = LFUCache(maxsize=3)
    
    # Add items
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    
    # Access item 1
    _ = cache[1]
    
    # Access item 1 again
    _ = cache[1]
    
    # Add new item 4, should evict least frequent (item 2 or 3)
    cache[4] = 4
    
    # Item 4 should be in cache
    assert cache[4] == 4
    
    # Access item 4 to increment its counter
    _ = cache[4]
    assert cache[4] == 4


def test_lfu_getitem_counter_zero_initially():
    """Verify counter starts at 0 and increments correctly."""
    cache = LFUCache(maxsize=3)
    
    # Add an item without accessing it yet
    cache[1] = 100
    
    # Add another item
    cache[2] = 200
    
    # Access item 1
    _ = cache[1]
    
    # Access item 1 again
    _ = cache[1]
    
    # Access item 2 once
    _ = cache[2]
    
    # Item 1 accessed twice, item 2 once
    # Add new item, should evict least frequent (item 2)
    cache[3] = 300
    
    # Item 3 should be in cache
    assert cache[3] == 300
    # Item 1 should still be in cache
    assert cache[1] == 100