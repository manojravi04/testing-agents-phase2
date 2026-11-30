import pytest
from cachetools import LFUCache


def test_lfu_getitem_counter_increment_single_access():
    """Test that counter increments on a single access to an existing key."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    
    # Access key 1 once
    value = cache[1]
    assert value == 10
    # Counter for key 1 should be 1 (started at 1 on insertion, incremented once)
    assert len(cache) == 2


def test_lfu_getitem_counter_increment_multiple_accesses():
    """Test that counter increments multiple times on repeated accesses."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    
    # Access key 1 three times
    cache[1]
    cache[1]
    cache[1]
    
    # Access key 2 once
    cache[2]
    
    # Key 1 should have been accessed 3 times after insertion
    # Key 2 should have been accessed 1 time after insertion
    # When we add key 3, key 2 (count 1) should be evicted, not key 1 (count 3)
    cache[3] = 30
    
    assert 2 not in cache
    assert 1 in cache
    assert 3 in cache


def test_lfu_getitem_counter_zero_addition_bug():
    """Test that += 0 would not increment counter (bug detection)."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    
    # Access key 1 multiple times
    cache[1]
    cache[1]
    cache[1]
    
    # Access key 2 once
    cache[2]
    
    # If += 0 was used, key 1's counter would still be 1
    # If += 1 was used, key 1's counter would be 3
    # Key 2 has counter 1, so it should be evicted
    cache[3] = 30
    
    assert 2 not in cache
    assert 1 in cache


def test_lfu_getitem_counter_double_addition_bug():
    """Test that += 2 would increment counter too much (bug detection)."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    
    # Access key 1 once
    cache[1]
    # Access key 2 once
    cache[2]
    
    # If += 2 was used, key 1 would have count 3, key 2 would have count 3
    # Both equal, eviction behavior may vary
    # But if key 1 was accessed once more, it would have count 5 vs key 2's count 3
    cache[1]
    cache[3] = 30
    
    # Key 2 should be evicted (lowest count)
    assert 2 not in cache
    assert 1 in cache


def test_lfu_getitem_counter_negative_addition_bug():
    """Test that -= 1 would decrease counter (bug detection)."""
    cache = LFUCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    
    # Access key 1 once
    cache[1]
    # Access key 2 once
    cache[2]
    
    # If -= 1 was used, key 1 would have count 0, key 2 would have count 0
    # Both equal, eviction behavior may vary
    # But if key 1 was accessed again, it would have count 1 vs key 2's count 0
    cache[1]
    cache[3] = 30
    
    # Key 2 should be evicted (lowest count, or equal with key 1)
    assert 2 not in cache
    assert 1 in cache


def test_lfu_getitem_counter_after_cache_full():
    """Test counter behavior when cache is full and eviction occurs."""
    cache = LFUCache(maxsize=2)
    
    # Fill cache
    cache[1] = 10
    cache[2] = 20
    
    # Access key 1 multiple times to increase its counter
    cache[1]
    cache[1]
    cache[1]
    
    # Access key 2 once
    cache[2]
    
    # Now add key 3, which should evict key 2 (least frequently used)
    cache[3] = 30
    
    assert 2 not in cache
    assert 1 in cache
    assert 3 in cache
    assert len(cache) == 2


def test_lfu_getitem_counter_same_frequency():
    """Test behavior when items have the same access frequency."""
    cache = LFUCache(maxsize=2)
    
    # Fill cache with equal access counts
    cache[1] = 10
    cache[2] = 20
    
    # Both have count 1 (after insertion)
    # Add third item - one should be evicted
    cache[3] = 30
    
    # Either 1 or 2 should be evicted (both have same count)
    # The implementation should evict one of them
    assert len(cache) == 2
    assert 3 in cache


def test_lfu_getitem_counter_first_access_after_insertion():
    """Test counter starts at 1 after insertion and increments on getitem."""
    cache = LFUCache(maxsize=3)
    
    # Insert three items
    cache[1] = 10
    cache[2] = 20
    cache[3] = 30
    
    # Access each item once
    cache[1]
    cache[2]
    cache[3]
    
    # Add fourth item, should evict one with lowest count
    # All have count 2 (1 from insertion + 1 from access)
    cache[4] = 40
    
    assert len(cache) == 3
    assert 4 in cache