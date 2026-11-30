import pytest
from cachetools import LFUCache


def test_popitem_returns_lfu_item():
    """Test that popitem returns the least frequently used item."""
    cache = LFUCache(maxsize=3)
    cache[1] = 'a'  # frequency: 1
    cache[2] = 'b'  # frequency: 1
    # Both items have equal frequency, popitem should return one of them
    key, value = cache.popitem()
    assert key in (1, 2)
    assert value == 'a' if key == 1 else value == 'b'


def test_popitem_empty_cache_raises_keyerror():
    """Test that popitem raises KeyError when cache is empty."""
    cache = LFUCache(maxsize=3)
    with pytest.raises(KeyError):
        cache.popitem()


def test_popitem_with_frequency_difference():
    """Test that popitem removes the item with lower frequency."""
    cache = LFUCache(maxsize=2)
    cache[1] = 'a'  # frequency: 1
    cache[2] = 'b'  # frequency: 1
    # Access item 1 to increase its frequency
    _ = cache[1]  # frequency: 2
    # Now item 2 has frequency 1, item 1 has frequency 2
    # popitem should return item 2 (least frequently used)
    key, value = cache.popitem()
    assert key == 2
    assert value == 'b'


def test_popitem_updates_cache_size():
    """Test that popitem correctly reduces cache size."""
    cache = LFUCache(maxsize=3)
    cache[1] = 'a'
    cache[2] = 'b'
    cache[3] = 'c'
    # Cache has 3 items
    assert len(cache) == 3
    # Pop one item
    cache.popitem()
    # Cache should now have 2 items
    assert len(cache) == 2


def test_popitem_with_multiple_accesses():
    """Test popitem with items accessed multiple times."""
    cache = LFUCache(maxsize=3)
    cache[1] = 'a'  # frequency: 1
    cache[2] = 'b'  # frequency: 1
    cache[3] = 'c'  # frequency: 1
    # Access items 1 and 2 multiple times
    _ = cache[1]  # frequency: 2
    _ = cache[2]  # frequency: 2
    _ = cache[1]  # frequency: 3
    # Item 3 has frequency 1, should be least frequently used
    key, value = cache.popitem()
    assert key == 3
    assert value == 'c'


def test_popitem_after_full_cache_eviction():
    """Test popitem behavior when cache is full and eviction occurs."""
    cache = LFUCache(maxsize=2)
    cache[1] = 'a'  # frequency: 1
    cache[2] = 'b'  # frequency: 1
    # Add a third item, should evict least frequently used
    cache[3] = 'c'  # evicts item 1 or 2 (both freq 1)
    # Cache now has 2 items
    assert len(cache) == 2
    # The remaining items should still be accessible
    assert cache[2] == 'b' or cache[1] == 'a'


def test_popitem_returns_correct_value():
    """Test that popitem returns the correct value for the key."""
    cache = LFUCache(maxsize=3)
    cache[1] = 'first'
    cache[2] = 'second'
    # Get the least frequently used item
    key, value = cache.popitem()
    assert value == 'first' if key == 1 else value == 'second'
    # Verify the key is no longer in cache
    assert key not in cache


def test_popitem_with_single_item_cache():
    """Test popitem on a cache with exactly one item."""
    cache = LFUCache(maxsize=1)
    cache[1] = 'only'
    # Cache has 1 item
    assert len(cache) == 1
    # Pop the only item
    key, value = cache.popitem()
    assert key == 1
    assert value == 'only'
    # Cache should now be empty
    assert len(cache) == 0