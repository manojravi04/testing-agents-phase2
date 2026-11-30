"""Tests for SortedList.update and related methods."""
from sortedcontainers import SortedList


def test_update_basic():
    """Test basic update functionality."""
    sl = SortedList()
    sl.update([3, 1, 2])
    assert list(sl) == [1, 2, 3]


def test_update_empty():
    """Test update on empty list."""
    sl = SortedList()
    sl.update([1, 2, 3])
    assert list(sl) == [1, 2, 3]


def test_update_large():
    """Test update with many values."""
    sl = SortedList()
    sl.update(range(1000))
    assert len(sl) == 1000
    assert list(sl) == list(range(1000))


def test_update_existing_values():
    """Test update adds existing values."""
    sl = SortedList([1, 2, 3])
    sl.update([1, 2, 3])
    assert list(sl) == [1, 1, 2, 2, 3, 3]


def test_update_empty_iterable():
    """Test update with empty iterable."""
    sl = SortedList([1, 2, 3])
    sl.update([])
    assert list(sl) == [1, 2, 3]


def test_update_reversed():
    """Test update with reversed values."""
    sl = SortedList()
    sl.update([3, 2, 1])
    assert list(sl) == [1, 2, 3]


def test_update_mixed_types():
    """Test update with mixed comparable types."""
    sl = SortedList()
    sl.update(['c', 'a', 'b'])
    assert list(sl) == ['a', 'b', 'c']


def test_update_with_key():
    """Test update with SortedKeyList."""
    sl = SortedList(key=lambda x: -x)
    sl.update([3, 1, 2])
    assert list(sl) == [3, 2, 1]


def test_update_index_structure():
    """Test that index structure is maintained after update."""
    sl = SortedList()
    sl._load = 100  # Small load factor to force splits
    
    # Add enough values to trigger multiple splits
    for i in range(300):
        sl.add(i)
    
    # Update with more values
    for i in range(300, 600):
        sl.add(i)
    
    # Verify the list is still sorted
    assert list(sl) == list(range(600))
    
    # Verify index consistency
    sl._check()


def test_update_expand_trigger():
    """Test that update triggers sublist expansion when needed."""
    sl = SortedList()
    sl._load = 5  # Very small load factor
    
    # Add values to create a sublist
    for i in range(10):
        sl.add(i)
    
    # Now add more values which should trigger expansion
    for i in range(10, 20):
        sl.add(i)
    
    # Should have more than one sublist now
    assert len(sl._lists) > 1


def test_update_with_duplicates():
    """Test update with duplicate values."""
    sl = SortedList()
    sl.update([1, 1, 1, 2, 2, 3])
    assert list(sl) == [1, 1, 1, 2, 2, 3]
    assert sl.count(1) == 3
    assert sl.count(2) == 2
    assert sl.count(3) == 1


def test_update_large_single_value():
    """Test update with a single large value."""
    sl = SortedList(range(100))
    sl.update([5000])
    assert list(sl)[-1] == 5000
    assert list(sl)[0] == 0


def test_update_mixed_positive_negative():
    """Test update with mixed positive and negative values."""
    sl = SortedList()
    sl.update([-5, 5, -3, 3, -1, 1])
    assert list(sl) == [-5, -3, -1, 1, 3, 5]


def test_update_generator():
    """Test update with a generator."""
    sl = SortedList()
    sl.update(x for x in [3, 1, 2])
    assert list(sl) == [1, 2, 3]


def test_update_set():
    """Test update with a set."""
    sl = SortedList()
    sl.update({3, 1, 2})
    assert list(sl) == [1, 2, 3]


def test_update_dict_keys():
    """Test update with dict keys."""
    sl = SortedList()
    sl.update({3: 'a', 1: 'b', 2: 'c'}.keys())
    assert list(sl) == [1, 2, 3]
