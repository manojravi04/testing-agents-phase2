from operator import neg
import pytest
from sortedcontainers import SortedKeyList

def test_remove_from_empty_list_raises():
    """Test removing from empty list raises ValueError."""
    sl = SortedKeyList()
    with pytest.raises(ValueError, match='not in list'):
        sl.remove(1)

def test_remove_from_single_element_list():
    """Test removing the only element from list."""
    sl = SortedKeyList([1])
    sl.remove(1)
    assert list(sl) == []

def test_remove_from_list_with_key_function():
    """Test remove with neg key function (values sorted descending)."""
    sl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    sl.remove(5)
    assert list(sl) == [4, 3, 2, 1]

def test_remove_nonexistent_value_raises():
    """Test removing value not in list raises ValueError."""
    sl = SortedKeyList([1, 2, 3])
    with pytest.raises(ValueError, match='not in list'):
        sl.remove(0)

def test_remove_middle_element():
    """Test removing element from middle of list."""
    sl = SortedKeyList([1, 2, 3, 4, 5])
    sl.remove(3)
    assert list(sl) == [1, 2, 4, 5]

def test_remove_with_duplicate_values():
    """Test removing one of duplicate values."""
    sl = SortedKeyList([1, 1, 1, 1])
    sl.remove(1)
    assert list(sl) == [1, 1, 1]

def test_remove_all_duplicates():
    """Test removing all duplicate values."""
    sl = SortedKeyList([1, 1, 1])
    sl.remove(1)
    sl.remove(1)
    sl.remove(1)
    assert list(sl) == []

def test_remove_multiple_times_sequentially():
    """Test removing multiple elements in sequence."""
    sl = SortedKeyList([1, 2, 3, 4, 5])
    sl.remove(1)
    sl.remove(3)
    sl.remove(5)
    assert list(sl) == [2, 4]

def test_remove_from_list_of_size_two():
    """Test remove with list of size 2 (boundary for internal structure)."""
    sl = SortedKeyList([1, 2])
    sl.remove(1)
    assert list(sl) == [2]
    sl.remove(2)
    assert list(sl) == []
    with pytest.raises(ValueError, match='not in list'):
        sl.remove(0)

def test_remove_with_key_and_duplicates():
    """Test remove with key function and duplicate values."""
    sl = SortedKeyList([1, 2, 1, 2, 1], key=neg)
    sl.remove(2)
    assert list(sl) == [1, 1, 1]
