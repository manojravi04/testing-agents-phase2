"""Tests for SortedList.bisect_left focusing on edge cases and unchecked lines."""
from sortedcontainers import SortedList

def test_empty_list_with_negative_value():
    """Test bisect_left on empty list with negative value."""
    sl = SortedList()
    result = sl.bisect_left(-100)
    assert result == 0, f'Expected 0 for empty list, got {result}'

def test_empty_list_with_string():
    """Test bisect_left on empty list with string value."""
    sl = SortedList()
    result = sl.bisect_left('test')
    assert result == 0, f'Expected 0 for empty list, got {result}'

def test_single_element_list():
    """Test bisect_left with single element list."""
    sl = SortedList([10])
    assert sl.bisect_left(5) == 0
    assert sl.bisect_left(10) == 0
    assert sl.bisect_left(15) == 1

def test_two_element_list():
    """Test bisect_left with two element list."""
    sl = SortedList([10, 20])
    assert sl.bisect_left(5) == 0
    assert sl.bisect_left(10) == 0
    assert sl.bisect_left(15) == 1
    assert sl.bisect_left(20) == 1
    assert sl.bisect_left(25) == 2

def test_multiple_duplicates():
    """Test bisect_left with multiple duplicate values."""
    sl = SortedList([5, 5, 5, 10, 10])
    assert sl.bisect_left(5) == 0
    assert sl.bisect_left(10) == 3
    assert sl.bisect_left(7) == 3

def test_after_adding_elements():
    """Test bisect_left after adding elements to empty list."""
    sl = SortedList()
    sl.add(10)
    sl.add(5)
    sl.add(15)
    assert sl.bisect_left(5) == 0
    assert sl.bisect_left(10) == 1
    assert sl.bisect_left(15) == 2
    assert sl.bisect_left(7) == 1
    assert sl.bisect_left(12) == 2

def test_insertion_point_matches_documentation():
    """Test that bisect_left matches documented behavior from docstring."""
    sl = SortedList([10, 11, 12, 13, 14])
    assert sl.bisect_left(12) == 2
    assert sl.bisect_left(10) == 0
    assert sl.bisect_left(11) == 1
    assert sl.bisect_left(13) == 3
    assert sl.bisect_left(14) == 4
    assert sl.bisect_left(15) == 5
