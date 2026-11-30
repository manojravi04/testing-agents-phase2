import pytest
from cachetools import TLRUCache

class FakeTimer:
    """Fake timer for testing TLRUCache."""

    def __init__(self, start=0):
        self._time = start

    def __enter__(self):
        return self._time

    def __exit__(self, *args):
        pass

    def __call__(self):
        return self._time

    def __iter__(self):
        return iter([])

    def __next__(self):
        raise StopIteration

def test_iter_empty_cache():
    """Test that empty cache returns empty iterator."""
    timer = FakeTimer(start=0)
    cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: 10, timer=timer)
    keys = list(cache)
    assert keys == [], 'Empty cache should return empty iterator'

def test_iter_single_valid_item():
    """Test iterator with single valid item."""
    timer = FakeTimer(start=0)
    cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: 10, timer=timer)
    cache[1] = 1
    keys = list(cache)
    assert keys == [1], 'Single valid item should be returned'

def test_iter_expired_item_not_removed():
    """Test that expired but not removed items are excluded."""
    timer = FakeTimer(start=0)
    cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: 5, timer=timer)
    cache[1] = 1
    timer._time = 10
    keys = list(cache)
    assert keys == [], 'Expired item (not removed) should not be yielded'

def test_iter_removed_item_not_expired():
    """Test that removed but not expired items are excluded."""
    timer = FakeTimer(start=0)
    cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: 20, timer=timer)
    cache[1] = 1
    del cache[1]
    keys = list(cache)
    assert keys == [], 'Removed item (not expired) should not be yielded'

def test_iter_both_expired_and_removed():
    """Test item that is both expired and removed."""
    timer = FakeTimer(start=0)
    cache = TLRUCache(maxsize=1, ttu=lambda k, v, t: 5, timer=timer)
    cache[1] = 1
    del cache[1]
    timer._time = 10
    keys = list(cache)
    assert keys == [], 'Item that is both expired and removed should not be yielded'

def test_iter_with_long_sequence_of_operations():
    """Test iterator after multiple add/remove cycles."""
    timer = FakeTimer(start=0)
    cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: 10, timer=timer)
    cache[1] = 1
    del cache[1]
    cache[2] = 2
    del cache[2]
    cache[3] = 3
    del cache[3]
    keys = list(cache)
    assert keys == [], 'Cache should be empty after all items removed'

def test_iter_with_items_at_different_expiry_boundaries():
    """Test items with different expiry times and mixed status."""
    timer = FakeTimer(start=0)
    cache = TLRUCache(maxsize=5, ttu=lambda k, v, t: 10, timer=timer)
    cache[1] = 1
    cache[2] = 2
    cache[3] = 3
    timer._time = 5
    keys = list(cache)
    assert keys == [1, 2, 3], 'All items should be valid at time 5'
    del cache[2]
    keys = list(cache)
    assert keys == [1, 3], 'Should have 1 and 3 after removing 2'
    timer._time = 15
    keys = list(cache)
    assert keys == [], 'All items should be expired at time 15'

def test_iter_with_ttu_zero():
    """Test with ttu=0 (items expire immediately)."""
    timer = FakeTimer(start=0)
    cache = TLRUCache(maxsize=3, ttu=lambda k, v, t: 0, timer=timer)
    cache[1] = 1
    keys = list(cache)
    assert keys == [], 'Item should be expired immediately with ttu=0'

def test_iter_with_many_items():
    """Test iterator with many items to verify ordering is preserved."""
    timer = FakeTimer(start=0)
    cache = TLRUCache(maxsize=10, ttu=lambda k, v, t: 100, timer=timer)
    for i in range(1, 11):
        cache[i] = i
    keys = list(cache)
    assert len(keys) == 10, 'Should have 10 items'
    assert keys == list(range(1, 11)), 'Keys should be in insertion order'
    del cache[5]
    del cache[10]
    keys = list(cache)
    assert len(keys) == 8, 'Should have 8 items after removals'
    assert keys == [1, 2, 3, 4, 6, 7, 8, 9], 'Remaining keys in order'
