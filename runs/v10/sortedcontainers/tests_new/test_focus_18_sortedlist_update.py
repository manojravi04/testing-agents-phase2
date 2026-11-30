from sortedcontainers import SortedList

def test_update_empty_list():
    """Test update on an empty sorted list - should always trigger reorganization."""
    sl = SortedList()
    sl.update([3, 1, 2])
    assert list(sl) == [1, 2, 3]
    assert sl._len == 3

def test_update_boundary_four_times_len():
    """Test update when len(values) * 4 equals self._len exactly.
    
    The condition is `if len(values) * 4 >= self._len:`
    When len(values)=3 and self._len=12, we have 12 >= 12, which should be True.
    This tests the boundary where the condition should trigger reorganization.
    """
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
    sl.update([13, 14, 15])
    assert list(sl) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
    assert sl._len == 15

def test_update_below_boundary():
    """Test update when len(values) * 4 is less than self._len.
    
    The condition is `if len(values) * 4 >= self._len:`
    When len(values)=2 and self._len=12, we have 8 >= 12, which is False.
    This tests the case where incremental add should be used.
    """
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
    sl.update([13, 14])
    assert list(sl) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
    assert sl._len == 14

def test_update_above_boundary():
    """Test update when len(values) * 4 is greater than self._len.
    
    The condition is `if len(values) * 4 >= self._len:`
    When len(values)=4 and self._len=12, we have 16 >= 12, which is True.
    This tests the case where reorganization should trigger.
    """
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
    sl.update([13, 14, 15, 16])
    assert list(sl) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
    assert sl._len == 16

def test_update_single_value():
    """Test update with a single value on a small list.
    
    When self._len is small (e.g., 0 or 1), the condition should trigger.
    """
    sl = SortedList([1, 2, 3])
    sl.update([4])
    assert list(sl) == [1, 2, 3, 4]
    assert sl._len == 4

def test_update_duplicate_values():
    """Test update with duplicate values - should maintain sorted order."""
    sl = SortedList([1, 3, 5])
    sl.update([2, 2, 4])
    assert list(sl) == [1, 2, 2, 3, 4, 5]
    assert sl._len == 6

def test_update_empty_iterable():
    """Test update with an empty iterable."""
    sl = SortedList([1, 2, 3])
    sl.update([])
    assert list(sl) == [1, 2, 3]
    assert sl._len == 3

def test_update_large_values():
    """Test update with large values to ensure sorting works correctly."""
    sl = SortedList([100, 200, 300])
    sl.update([10, 20, 30])
    assert list(sl) == [10, 20, 30, 100, 200, 300]
    assert sl._len == 6

def test_update_after_clear():
    """Test update behavior after clearing the list."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.clear()
    sl.update([1, 2, 3])
    assert list(sl) == [1, 2, 3]
    assert sl._len == 3

def test_update_boundary_one_element():
    """Test update when list has exactly one element.
    
    When self._len=1, the condition is len(values)*4 >= 1.
    For len(values)=1, we have 4 >= 1, which is True.
    """
    sl = SortedList([1])
    sl.update([2])
    assert list(sl) == [1, 2]
    assert sl._len == 2

def test_update_boundary_three_elements():
    """Test update when list has three elements.
    
    When self._len=3, the condition is len(values)*4 >= 3.
    For len(values)=1, we have 4 >= 3, which is True.
    For len(values)=0, we have 0 >= 3, which is False.
    """
    sl = SortedList([1, 2, 3])
    sl.update([4])
    assert list(sl) == [1, 2, 3, 4]
    assert sl._len == 4
