"""Tests for SortedList._delete focusing on unchecked lines."""
from sortedcontainers import SortedList

def test_delete_single_element_load_boundary():
    """Test deleting when len_lists_pos is exactly at load boundary."""
    sl = SortedList()
    sl.add(1)
    sl.add(2)
    sl.add(3)
    sl._check()
    sl._delete(0, 0)
    assert list(sl) == [2, 3]
    assert sl._len == 2
    sl._check()

def test_delete_single_element_small_list():
    """Test deleting from a small list (len(_lists) == 1)."""
    sl = SortedList([1, 2, 3])
    sl._check()
    sl._delete(0, 0)
    assert list(sl) == [2, 3]
    assert sl._len == 2
    sl._check()

def test_delete_multiple_elements_load_boundary():
    """Test deleting when len_lists_pos > load>>1."""
    sl = SortedList()
    sl.update(range(100))
    sl._check()
    sl._delete(0, 50)
    assert list(sl) == list(range(100))[:50] + list(range(100))[51:]
    assert sl._len == 99
    sl._check()

def test_delete_from_two_lists_merge():
    """Test deleting from one of two lists (should merge)."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl._check()
    sl._delete(0, 2)
    assert list(sl) == [1, 2, 4, 5]
    assert sl._len == 4
    sl._check()

def test_delete_last_element_single_list():
    """Test deleting the last element from a single list."""
    sl = SortedList([1, 2, 3])
    sl._check()
    sl._delete(0, 2)
    assert list(sl) == [1, 2]
    assert sl._len == 2
    sl._check()

def test_delete_first_element_single_list():
    """Test deleting the first element from a single list."""
    sl = SortedList([1, 2, 3])
    sl._check()
    sl._delete(0, 0)
    assert list(sl) == [2, 3]
    assert sl._len == 2
    sl._check()

def test_delete_middle_element_single_list():
    """Test deleting a middle element from a single list."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl._check()
    sl._delete(0, 2)
    assert list(sl) == [1, 2, 4, 5]
    assert sl._len == 4
    sl._check()

def test_delete_from_multiple_lists():
    """Test deleting from a list when there are multiple lists."""
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    sl._load = 5
    sl._check()
    sl._delete(0, 4)
    assert sl._len == 9
    sl._check()

def test_delete_from_single_list_after_multiple_deletes():
    """Test deleting after multiple deletes have reduced list size."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl._check()
    sl._delete(0, 0)
    sl._delete(0, 0)
    sl._delete(0, 0)
    assert list(sl) == [4, 5]
    assert sl._len == 2
    sl._check()
