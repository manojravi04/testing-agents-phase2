from operator import neg
from sortedcontainers import SortedKeyList
import pytest

def test_remove_single_element():
    """Test removing the only element."""
    sl = SortedKeyList([1])
    sl.remove(1)
    assert list(sl) == []

def test_remove_first_element():
    """Test removing first element from list."""
    sl = SortedKeyList([1, 2, 3, 4, 5])
    sl.remove(1)
    assert list(sl) == [2, 3, 4, 5]

def test_remove_last_element():
    """Test removing last element from list."""
    sl = SortedKeyList([1, 2, 3, 4, 5])
    sl.remove(5)
    assert list(sl) == [1, 2, 3, 4]

def test_remove_middle_element():
    """Test removing middle element from list."""
    sl = SortedKeyList([1, 2, 3, 4, 5])
    sl.remove(3)
    assert list(sl) == [1, 2, 4, 5]

def test_remove_with_duplicates():
    """Test removing one occurrence of duplicate value."""
    sl = SortedKeyList([1, 2, 2, 3])
    sl.remove(2)
    assert list(sl) == [1, 2, 3]

def test_remove_after_clear():
    """Test remove after clearing list."""
    sl = SortedKeyList([1, 2, 3])
    sl.clear()
    with pytest.raises(ValueError, match='not in list'):
        sl.remove(1)
