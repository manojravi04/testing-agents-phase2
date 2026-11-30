from sortedcontainers import SortedList

def test_update_empty_sortedList():
    """Test update on an empty SortedList."""
    sl = SortedList()
    sl.update([3, 1, 2])
    assert list(sl) == [1, 2, 3]

def test_update_small_values_below_threshold():
    """Test update when values are small compared to existing list length.
    
    When len(values) * 4 < self._len, values are added one by one.
    For a list of length 10, we need at least 3 values to trigger rebuild.
    With 2 values (2 * 4 = 8 < 10), we add one by one.
    """
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    sl.update([11, 12])
    assert list(sl) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]

def test_update_values_at_threshold():
    """Test update when len(values) * 4 == self._len.
    
    When len(values) * 4 >= self._len, rebuild happens.
    For a list of length 10, we need exactly 3 values (3 * 4 = 12 >= 10).
    """
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    sl.update([11, 12, 13])
    assert list(sl) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]

def test_update_values_just_above_threshold():
    """Test update when len(values) * 4 > self._len.
    
    For a list of length 10, we need 3 values (3 * 4 = 12 > 10).
    """
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    sl.update([11, 12, 13, 14])
    assert list(sl) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]

def test_update_empty_values():
    """Test update with empty iterable."""
    sl = SortedList([1, 2, 3])
    sl.update([])
    assert list(sl) == [1, 2, 3]

def test_update_single_value():
    """Test update with a single value."""
    sl = SortedList([1, 2, 3])
    sl.update([4])
    assert list(sl) == [1, 2, 3, 4]

def test_update_values_inserted_in_middle():
    """Test update with values that should be inserted in the middle."""
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    sl.update([5, 6, 7])
    assert list(sl) == [1, 2, 3, 4, 5, 5, 6, 6, 7, 7, 8, 9, 10]

def test_update_with_unsorted_values():
    """Test update with values in reverse order."""
    sl = SortedList()
    sl.update([10, 8, 6, 4, 2])
    assert list(sl) == [2, 4, 6, 8, 10]

def test_update_maintains_sorted_order():
    """Test that update maintains sorted order of the entire list."""
    sl = SortedList([10, 20, 30])
    sl.update([5, 15, 25])
    assert list(sl) == [5, 10, 15, 20, 25, 30]
