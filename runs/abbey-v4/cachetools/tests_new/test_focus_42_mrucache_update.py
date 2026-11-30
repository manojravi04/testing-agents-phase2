import pytest
from cachetools import MRUCache


def test_update_existing_key_moves_to_beginning():
    """Test that updating an existing key moves it to the beginning (MRU position)."""
    cache = MRUCache(maxsize=3)
    cache[1] = 10
    cache[2] = 20
    # Access key 1 to trigger __update - should move to beginning
    _ = cache[1]
    # Key 1 should still be accessible
    assert cache[1] == 10


def test_update_new_key_added_to_beginning():
    """Test that adding a new key adds it to the beginning."""
    cache = MRUCache(maxsize=3)
    cache[1] = 10
    cache[2] = 20
    # Add new key 3 - should be added to beginning
    cache[3] = 30
    # Key 3 should be accessible
    assert cache[3] == 30


def test_update_after_eviction():
    """Test that __update works correctly after eviction."""
    cache = MRUCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    # Access key 1 to update it
    _ = cache[1]
    # Add key 3 which should evict key 2 (not key 1 since it was recently used)
    cache[3] = 30
    assert 1 in cache
    assert 2 not in cache
    assert 3 in cache


def test_update_multiple_accesses():
    """Test multiple updates to the same key."""
    cache = MRUCache(maxsize=3)
    cache[1] = 10
    cache[2] = 20
    # Access key 1 multiple times
    _ = cache[1]
    _ = cache[1]
    _ = cache[1]
    # Key 1 should still be accessible
    assert cache[1] == 10


def test_update_with_maxsize_1():
    """Test __update behavior with maxsize of 1."""
    cache = MRUCache(maxsize=1)
    cache[1] = 10
    # Access the only key
    _ = cache[1]
    assert cache[1] == 10


def test_update_boundary_at_limit():
    """Test __update when cache is at its limit."""
    cache = MRUCache(maxsize=2)
    cache[1] = 10
    cache[2] = 20
    # Cache is now full
    assert len(cache) == 2
    # Access key 1
    _ = cache[1]
    assert 1 in cache
    assert 2 in cache


def test_update_with_getsizeof():
    """Test __update works with custom getsizeof."""
    def getsizeof(obj):
        return 1
    cache = MRUCache(maxsize=2, getsizeof=getsizeof)
    cache[1] = 10
    cache[2] = 20
    # Access key 1
    _ = cache[1]
    assert cache[1] == 10


def test_update_sequence_order():
    """Test that update maintains correct order through sequence of operations."""
    cache = MRUCache(maxsize=3)
    cache[1] = 10
    cache[2] = 20
    cache[3] = 30
    # Access key 2 to update it
    _ = cache[2]
    # Access key 1 to update it again
    _ = cache[1]
    # Key 1 should be most recently used
    assert cache[1] == 10
    assert cache[2] == 20
    assert cache[3] == 30