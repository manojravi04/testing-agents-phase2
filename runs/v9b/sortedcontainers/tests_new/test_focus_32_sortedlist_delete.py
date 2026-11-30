"""Tests for SortedList._delete focusing on unchecked lines."""
from sortedcontainers import SortedList

def test_delete_single_list_below_half_load():
    """Test deletion when list length is below half load level - triggers merge."""
    sl = SortedList(range(10))
    sl._load = 10
    del sl[0]
    sl._check()
    assert len(sl) == 9

def test_delete_single_list_at_half_load_boundary():
    """Test deletion when list length is exactly at half load level."""
    sl = SortedList(range(10))
    sl._load = 10
    sl._load = 10
    del sl[0]
    del sl[0]
    del sl[0]
    del sl[0]
    del sl[0]
    sl._check()
    assert len(sl) == 5

def test_delete_first_list_empty_result():
    """Test deleting from first list when it becomes empty."""
    sl = SortedList(range(5))
    sl._load = 10
    for _ in range(5):
        sl.pop()
    sl._check()
    assert len(sl) == 0
    assert sl._lists == []
    assert sl._maxes == []
    assert sl._index == []

def test_delete_single_element_list():
    """Test deletion from a list with single element."""
    sl = SortedList([1])
    sl._load = 10
    del sl[0]
    sl._check()
    assert len(sl) == 0
    assert sl._lists == []

def test_delete_from_middle_of_sorted_list():
    """Test deletion from middle of a sorted list."""
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    sl._load = 20
    del sl[4]
    sl._check()
    assert len(sl) == 9
    assert list(sl) == [1, 2, 3, 4, 6, 7, 8, 9, 10]
