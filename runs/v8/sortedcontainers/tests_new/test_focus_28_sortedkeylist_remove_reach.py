from operator import neg
import pytest
from sortedcontainers import SortedKeyList

def test_remove_exercises_pos_plus_2_with_key_function():
    """Test pos += 2 logic with neg key function (descending order)."""
    sl = SortedKeyList(range(15), key=neg)
    sl.remove(7)
    assert list(sl) == [14, 13, 12, 11, 10, 9, 8, 6, 5, 4, 3, 2, 1, 0]

def test_remove_exercises_pos_plus_2_with_many_elements():
    """Test pos += 2 with a large list to ensure multiple sublists are used."""
    sl = SortedKeyList(range(100))
    sl.remove(50)
    sl.remove(51)
    sl.remove(52)
    assert 50 not in sl
    assert 51 not in sl
    assert 52 not in sl

def test_remove_exercises_pos_plus_2_with_duplicates():
    """Test pos += 2 when there are duplicate values across sublists."""
    sl = SortedKeyList([1, 2, 1, 2, 1, 2])
    sl.remove(1)
    assert list(sl) == [2, 1, 2, 1, 2]
    sl.remove(1)
    assert list(sl) == [2, 1, 2, 2]
    sl.remove(1)
    assert list(sl) == [2, 2, 2]

def test_remove_exercises_pos_plus_2_with_boundary_values():
    """Test pos += 2 at boundary values (0, 1, 2, etc.)."""
    sl = SortedKeyList([0, 1, 2, 3, 4, 5])
    sl.remove(0)
    assert list(sl) == [1, 2, 3, 4, 5]
    sl.remove(1)
    assert list(sl) == [2, 3, 4, 5]
    sl.remove(2)
    assert list(sl) == [3, 4, 5]

def test_remove_exercises_pos_plus_2_with_key_and_duplicates():
    """Test pos += 2 with key function and duplicate values."""
    sl = SortedKeyList([1, 2, 1, 2, 1], key=neg)
    sl.remove(2)
    assert list(sl) == [2, 1, 1, 1]
    sl.remove(2)
    assert list(sl) == [1, 1, 1]
