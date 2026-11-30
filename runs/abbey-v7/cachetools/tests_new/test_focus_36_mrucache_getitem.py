import pytest
import warnings
from cachetools import MRUCache


def test_getitem_existing_key_updates_order():
    """Test that getting an existing key updates it to most recently used."""
    with warnings.catch_warnings(record=True):
        warnings.simplefilter("always")
        cache = MRUCache(maxsize=3)
    cache[1] = "first"
    cache[2] = "second"
    cache[3] = "third"
    
    # Get key 1 (currently MRO) - should update to MRU
    val = cache[1]
    assert val == "first"
    # After getting 1, it should be MRU, so 2 and 3 are less used
    # Adding a new key should evict 2 (least used)
    cache[4] = "fourth"
    assert 2 not in cache, "Key 2 should have been evicted as it was least used"
    assert 1 in cache
    assert 3 in cache
    assert 4 in cache


def test_getitem_missing_key_raises_keyerror():
    """Test that getting a missing key raises KeyError."""
    with warnings.catch_warnings(record=True):
        warnings.simplefilter("always")
        cache = MRUCache(maxsize=3)
    
    with pytest.raises(KeyError):
        cache[99]


def test_getitem_missing_key_does_not_update_cache():
    """Test that getting a missing key does not update cache state."""
    with warnings.catch_warnings(record=True):
        warnings.simplefilter("always")
        cache = MRUCache(maxsize=3)
    cache[1] = "one"
    cache[2] = "two"
    cache[3] = "three"
    
    # Get key 1, then try to get missing key 99
    cache[1]
    with pytest.raises(KeyError):
        cache[99]
    
    # Now add a new key - should evict 2 (least used), not 1
    cache[4] = "four"
    assert 2 not in cache
    assert 1 in cache


def test_getitem_empty_cache_raises_keyerror():
    """Test getting from empty cache raises KeyError."""
    with warnings.catch_warnings(record=True):
        warnings.simplefilter("always")
        cache = MRUCache(maxsize=3)
    
    with pytest.raises(KeyError):
        cache[1]


def test_getitem_at_maxsize_updates_mru():
    """Test that getting a key at maxsize updates it to MRU."""
    with warnings.catch_warnings(record=True):
        warnings.simplefilter("always")
        cache = MRUCache(maxsize=2)
    cache[1] = "one"
    cache[2] = "two"
    
    # Get key 1 to update its order
    cache[1]
    # Now add new key - should evict 2 (least used)
    cache[3] = "three"
    assert 2 not in cache
    assert 1 in cache
    assert 3 in cache


def test_getitem_multiple_accesses_updates_order():
    """Test that multiple getitem calls properly update MRU order."""
    with warnings.catch_warnings(record=True):
        warnings.simplefilter("always")
        cache = MRUCache(maxsize=4)
    cache[1] = "one"
    cache[2] = "two"
    cache[3] = "three"
    cache[4] = "four"
    
    # Access keys in different order
    cache[2]  # 2 becomes MRU
    cache[1]  # 1 becomes MRU
    cache[3]  # 3 becomes MRU
    
    # Now add new key - should evict 4 (least used)
    cache[5] = "five"
    assert 4 not in cache
    assert 1 in cache
    assert 2 in cache
    assert 3 in cache
    assert 5 in cache


def test_getitem_with_maxsize_one():
    """Test MRUCache with maxsize=1."""
    with warnings.catch_warnings(record=True):
        warnings.simplefilter("always")
        cache = MRUCache(maxsize=1)
    cache[1] = "one"
    
    # Get the key to update order
    val = cache[1]
    assert val == "one"
    
    # Add new key - should evict the old one
    cache[2] = "two"
    assert 1 not in cache
    assert 2 in cache


def test_getitem_preserves_values():
    """Test that getitem returns the correct value."""
    with warnings.catch_warnings(record=True):
        warnings.simplefilter("always")
        cache = MRUCache(maxsize=3)
    cache[1] = "value_one"
    cache[2] = "value_two"
    cache[3] = "value_three"
    
    assert cache[1] == "value_one"
    assert cache[2] == "value_two"
    assert cache[3] == "value_three"
    
    # After getting, the order should be updated
    cache[1]  # 1 is now MRU
    cache[4] = "value_four"
    assert 2 not in cache  # 2 was least used
    assert 1 in cache
    assert 3 in cache
    assert 4 in cache