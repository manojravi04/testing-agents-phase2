# Bug detection plan for SortedList.count:
# line 1248-1249: Empty _maxes should return 0, not 1 (reached by count on empty list)
# line 1253-1254: pos_left == len(_maxes) should return self._len, not 0 (reached by count > all)
# line 1260-1261: pos_right == len(_maxes) should return self._len - left, not self._len + left
# line 1265-1266: pos_left != pos_right should return right - left, not right + left
# line 1270: return right - left, not right + left

import pytest
from sortedcontainers.sortedlist import SortedList








def test_count_multiple_occurrences():
    """Test count with multiple occurrences.
    
    From docstring: sl.count(3) should return 3 for [1, 2, 2, 3, 3, 3, 4, 4, 4, 4].
    """
    sl = SortedList([1, 2, 2, 3, 3, 3, 4, 4, 4, 4])
    assert sl.count(3) == 3
    assert sl.count(4) == 4
    assert sl.count(2) == 2


def test_count_single_occurrence():
    """Test count for value with single occurrence.
    
    From docstring: count should return number of occurrences.
    """
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl.count(3) == 1


def test_count_with_repeated_values():
    """Test count with many repeated values.
    
    From docstring: count should return number of occurrences.
    """
    sl = SortedList([5] * 10)
    assert sl.count(5) == 10


def test_count_zeros():
    """Test count with zero values.
    
    From docstring: count should work with any comparable values.
    """
    sl = SortedList([0, 0, 0, 1, 1, 2])
    assert sl.count(0) == 3
    assert sl.count(1) == 2
    assert sl.count(2) == 1


def test_count_negative_numbers():
    """Test count with negative numbers.
    
    From docstring: count should work with any comparable values.
    """
    sl = SortedList([-3, -2, -1, 0, 1, 2, 3])
    assert sl.count(-1) == 1
    assert sl.count(0) == 1
    assert sl.count(3) == 1


def test_count_after_operations():
    """Test count after adding and removing elements.
    
    From docstring: count should reflect current state of list.
    """
    sl = SortedList([1, 2, 3])
    sl.add(2)
    sl.add(2)
    assert sl.count(2) == 3
    sl.remove(2)
    assert sl.count(2) == 2


def test_count_all_same():
    """Test count when all elements are the same.
    
    From docstring example: sl.count(3) should return 3 for [1, 2, 2, 3, 3, 3, 4, 4, 4, 4].
    """
    sl = SortedList([1, 2, 2, 3, 3, 3, 4, 4, 4, 4])
    assert sl.count(3) == 3
