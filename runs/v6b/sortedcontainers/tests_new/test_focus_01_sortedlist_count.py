import pytest
from sortedcontainers import SortedList

def test_count_single_occurrence():
    """Test counting a value that appears exactly once.
    
    Expected: 1 occurrence.
    """
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl.count(3) == 1

def test_count_multiple_occurrences():
    """Test counting a value that appears multiple times.
    
    From docstring example: [1, 2, 2, 3, 3, 3, 4, 4, 4, 4].count(3) should be 3.
    """
    sl = SortedList([1, 2, 2, 3, 3, 3, 4, 4, 4, 4])
    assert sl.count(3) == 3

def test_count_all_occurrences_of_max_value():
    """Test counting the maximum value that spans multiple lists.
    
    Expected: 4 occurrences of value 4 in [1, 2, 2, 3, 3, 3, 4, 4, 4, 4].
    """
    sl = SortedList([1, 2, 2, 3, 3, 3, 4, 4, 4, 4])
    assert sl.count(4) == 4

def test_count_first_value():
    """Test counting the minimum value.
    
    Expected: 1 occurrence of value 1 in [1, 2, 2, 3, 3, 3, 4, 4, 4, 4].
    """
    sl = SortedList([1, 2, 2, 3, 3, 3, 4, 4, 4, 4])
    assert sl.count(1) == 1

def test_count_with_many_duplicates():
    """Test counting with many duplicate values.
    
    Expected: 4 occurrences of value 1 in [1, 1, 1, 1, 2, 2, 3].
    """
    sl = SortedList([1, 1, 1, 1, 2, 2, 3])
    assert sl.count(1) == 4
    assert sl.count(2) == 2
    assert sl.count(3) == 1

def test_count_negative_values():
    """Test counting negative values.
    
    Expected: 3 occurrences of -1 in [-1, -1, -1, 0, 1, 2].
    """
    sl = SortedList([-1, -1, -1, 0, 1, 2])
    assert sl.count(-1) == 3

def test_count_float_values():
    """Test counting float values.
    
    Expected: 2 occurrences of 1.5 in [1.0, 1.5, 1.5, 2.0].
    """
    sl = SortedList([1.0, 1.5, 1.5, 2.0])
    assert sl.count(1.5) == 2
