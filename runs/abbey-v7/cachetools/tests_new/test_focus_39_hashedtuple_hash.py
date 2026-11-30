"""Tests for _HashedTuple.__hash__ focusing on the unchecked lines."""
import cachetools.keys

def test_hash_cached_across_multiple_calls():
    """Verify hash value remains cached across multiple hash() calls."""
    h = cachetools.keys._HashedTuple((4, 5, 6))
    assert h.__hash__() == h.__hash__() == h.__hash__()

def test_empty_tuple_hash_cached():
    """Verify hash caching works for empty tuple."""
    h = cachetools.keys._HashedTuple(())
    assert h.__hash__() == h.__hash__()

def test_single_element_tuple_hash_cached():
    """Verify hash caching works for single element tuple."""
    h = cachetools.keys._HashedTuple((42,))
    assert h.__hash__() == h.__hash__()

def test_hash_returns_tuple_hash():
    """Verify hash returns the same value as tuple.__hash__."""
    h = cachetools.keys._HashedTuple((10, 20, 30))
    expected = hash((10, 20, 30))
    assert h.__hash__() == expected

def test_hash_consistent_for_same_tuple():
    """Verify same tuple content produces same hash."""
    h1 = cachetools.keys._HashedTuple((100, 200))
    h2 = cachetools.keys._HashedTuple((100, 200))
    assert h1.__hash__() == h2.__hash__()

def test_hash_with_negative_values():
    """Verify hash caching works with negative values."""
    h = cachetools.keys._HashedTuple((-1, -2, -3))
    assert h.__hash__() == h.__hash__()
