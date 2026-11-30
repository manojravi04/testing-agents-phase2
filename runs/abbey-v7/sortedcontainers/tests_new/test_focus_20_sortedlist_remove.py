from sortedcontainers import SortedList
import pytest

def test_remove_first_element():
    """Test removing first element works correctly."""
    sl = SortedList([1, 2, 3])
    sl.remove(1)
    assert sl == [2, 3]

def test_remove_last_element():
    """Test removing last element works correctly."""
    sl = SortedList([1, 2, 3])
    sl.remove(3)
    assert sl == [1, 2]

def test_remove_middle_element():
    """Test removing middle element works correctly."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.remove(3)
    assert sl == [1, 2, 4, 5]

def test_remove_duplicate_first():
    """Test removing first of duplicate values."""
    sl = SortedList([1, 1, 1, 2])
    sl.remove(1)
    assert sl == [1, 1, 2]

def test_remove_duplicate_middle():
    """Test removing middle of duplicate values."""
    sl = SortedList([1, 2, 2, 3])
    sl.remove(2)
    assert sl == [1, 2, 3]

def test_remove_duplicate_last():
    """Test removing last of duplicate values."""
    sl = SortedList([1, 2, 2, 2])
    sl.remove(2)
    assert sl == [1, 2, 2]

def test_remove_single_element():
    """Test removing the only element from single-element list."""
    sl = SortedList([42])
    sl.remove(42)
    assert sl == []

def test_remove_with_duplicates_multiple():
    """Test removing one of multiple duplicates."""
    sl = SortedList([1, 1, 1, 1])
    sl.remove(1)
    assert sl == [1, 1, 1]

def test_remove_negative_numbers():
    """Test removing negative numbers works correctly."""
    sl = SortedList([-5, -3, -1, 0, 1, 3, 5])
    sl.remove(-3)
    assert sl == [-5, -1, 0, 1, 3, 5]

def test_remove_strings():
    """Test removing strings works correctly."""
    sl = SortedList(['a', 'b', 'c', 'd'])
    sl.remove('c')
    assert sl == ['a', 'b', 'd']

def test_remove_floats():
    """Test removing floats works correctly."""
    sl = SortedList([1.0, 2.5, 3.0, 4.5])
    sl.remove(2.5)
    assert sl == [1.0, 3.0, 4.5]

def test_remove_after_multiple_adds():
    """Test removing after multiple add operations."""
    sl = SortedList()
    sl.add(5)
    sl.add(3)
    sl.add(1)
    sl.add(4)
    sl.add(2)
    sl.remove(3)
    assert sl == [1, 2, 4, 5]

def test_remove_after_clear():
    """Test that clear empties the list."""
    sl = SortedList([1, 2, 3])
    sl.clear()
    assert sl == []

def test_remove_preserves_order():
    """Test that removal maintains sorted order."""
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    sl.remove(5)
    sl.remove(3)
    sl.remove(9)
    assert sl == [1, 2, 4, 6, 7, 8, 10]
