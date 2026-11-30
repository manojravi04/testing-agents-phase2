"""Tests for SortedKeyList.index focusing on unchecked lines."""
from sortedcontainers import SortedKeyList
from operator import neg
import pytest

def test_index_start_zero():
    """Test start=0 (boundary value).
    
    start=0 should search from the beginning of the list.
    Value 1 is at index 0, which is in range [0, 5), so should return 0.
    """
    skl = SortedKeyList([1, 2, 3, 4, 5])
    assert skl.index(1, start=0) == 0

def test_index_stop_zero():
    """Test stop=0 (boundary value).
    
    stop=0 means search range is [0, 0), which is empty.
    Value 1 is at index 0, but not in range [0, 0), so should raise ValueError.
    """
    skl = SortedKeyList([1, 2, 3, 4, 5])
    with pytest.raises(ValueError, match='1 is not in list'):
        skl.index(1, stop=0)

def test_index_start_one():
    """Test start=1 (boundary value).
    
    start=1 means search from index 1.
    Value 2 is at index 1, which is in range [1, 5), so should return 1.
    """
    skl = SortedKeyList([1, 2, 3, 4, 5])
    assert skl.index(2, start=1) == 1

def test_index_stop_one():
    """Test stop=1 (boundary value).
    
    stop=1 means search range is [0, 1), which includes only index 0.
    Value 1 is at index 0, which is in range [0, 1), so should return 0.
    """
    skl = SortedKeyList([1, 2, 3, 4, 5])
    assert skl.index(1, stop=1) == 0

def test_index_negative_start_and_stop():
    """Test both start and stop as negative indices.
    
    start=-1, stop=-1 with list [1,2,3,4,5].
    start=-1 becomes 4, stop=-1 becomes 4.
    Range [4, 4) is empty, so should raise ValueError.
    """
    skl = SortedKeyList([1, 2, 3, 4, 5])
    with pytest.raises(ValueError, match='3 is not in list'):
        skl.index(3, start=-1, stop=-1)

def test_index_value_not_in_range():
    """Test value exists in list but not in specified range.
    
    Value 5 is at index 4.
    start=0, stop=3 means range [0, 3), which does not include index 4.
    Should raise ValueError.
    """
    skl = SortedKeyList([1, 2, 3, 4, 5])
    with pytest.raises(ValueError, match='5 is not in list'):
        skl.index(5, start=0, stop=3)

def test_index_with_key_function():
    """Test index with key function and negative indices.
    
    With neg key, list [5,4,3,2,1] is sorted as [1,2,3,4,5].
    Value 3 is at index 2.
    start=-1 should become 4, so 3 is not in range [4, 5).
    """
    skl = SortedKeyList([5, 4, 3, 2, 1], key=neg)
    with pytest.raises(ValueError, match='3 is not in list'):
        skl.index(3, start=-1)

def test_index_empty_list():
    """Test index on empty list.
    
    Empty list should raise ValueError for any value.
    """
    skl = SortedKeyList()
    with pytest.raises(ValueError, match='1 is not in list'):
        skl.index(1)
