from sortedcontainers import SortedList

def test_update_with_existing_elements_below_threshold():
    """Test update when existing elements are below the rebuild threshold."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.update([6, 7, 8])
    assert list(sl) == [1, 2, 3, 4, 5, 6, 7, 8]
    assert sl._len == 8

def test_update_with_existing_elements_at_threshold():
    """Test update when values * 4 equals self._len (boundary case)."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.update([6, 7, 8, 9, 10])
    assert list(sl) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert sl._len == 10

def test_update_with_existing_elements_above_threshold():
    """Test update when values * 4 exceeds self._len."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.update([6, 7, 8, 9, 10, 11])
    assert list(sl) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
    assert sl._len == 11

def test_update_empty_iterable():
    """Test update with an empty iterable."""
    sl = SortedList([1, 2, 3])
    sl.update([])
    assert list(sl) == [1, 2, 3]
    assert sl._len == 3

def test_update_mixed_positive_negative():
    """Test update with mixed positive and negative values."""
    sl = SortedList([10, 20, 30])
    sl.update([-5, 0, 25])
    assert list(sl) == [-5, 0, 10, 20, 25, 30]
    assert sl._len == 6

def test_update_single_element():
    """Test update with a single element."""
    sl = SortedList([1, 2, 3])
    sl.update([100])
    assert list(sl) == [1, 2, 3, 100]
    assert sl._len == 4
