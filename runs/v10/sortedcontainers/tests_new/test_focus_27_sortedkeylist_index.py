from sortedcontainers import SortedKeyList
from operator import neg
import pytest

def test_index_negative_start_minus_one():
    """Test negative start index of -1 with value found."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    assert skl.index(5, start=-1) == 4

def test_index_negative_start_minus_one_not_found():
    """Test negative start index of -1 with value not in range."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    with pytest.raises(ValueError):
        skl.index(3, start=-1)

def test_index_negative_start_zero():
    """Test negative start index of 0 (should be treated as 0)."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    assert skl.index(3, start=0) == 2

def test_index_negative_start_one():
    """Test negative start index of 1."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    assert skl.index(3, start=1) == 2

def test_index_negative_stop_minus_one():
    """Test negative stop index of -1 with value found."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    assert skl.index(3, stop=-1) == 2

def test_index_negative_stop_zero():
    """Test negative stop index of 0 (should be treated as 0)."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    with pytest.raises(ValueError):
        skl.index(3, stop=0)

def test_index_negative_stop_one():
    """Test negative stop index of 1 with value found."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    assert skl.index(3, stop=-1) == 2

def test_index_with_key_function():
    """Test index with key function and negative indices."""
    skl = SortedKeyList([5, 4, 3, 2, 1], key=neg)
    assert skl.index(3) == 2

def test_index_with_key_function_negative_start():
    """Test index with key function and negative start."""
    skl = SortedKeyList([5, 4, 3, 2, 1], key=neg)
    assert skl.index(1, start=-1) == 4

def test_index_empty_list():
    """Test index on empty list raises ValueError."""
    skl = SortedKeyList()
    with pytest.raises(ValueError):
        skl.index(1)

def test_index_value_not_in_list():
    """Test that ValueError is raised when value is not in list."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    with pytest.raises(ValueError):
        skl.index(6)
