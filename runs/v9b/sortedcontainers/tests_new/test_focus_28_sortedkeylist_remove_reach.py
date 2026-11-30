"""Tests for SortedKeyList.remove focusing on line 2047: pos += 2

This line runs when the while loop continues and idx reaches len_sublist,
requiring traversal to the next sublist.
"""
from operator import neg
import pytest
from sortedcontainers import SortedKeyList

def test_remove_last_element_of_first_sublist():
    """Test removal when element is at end of first sublist.
    
    This should trigger pos += 2 to move to next sublist.
    """
    skl = SortedKeyList(range(100))
    result = skl.remove(99)
    assert result is None
    assert len(skl) == 99
    assert list(skl)[-1] == 98

def test_remove_middle_element_large_list():
    """Test removal from middle of list with multiple sublists.
    
    This exercises the while loop with potential pos += 2.
    """
    skl = SortedKeyList(range(200))
    result = skl.remove(100)
    assert result is None
    assert len(skl) == 199
    assert 100 not in skl

def test_remove_with_key_function_multiple_sublists():
    """Test removal with key function on large list.
    
    With key function, still need multiple sublists to trigger pos += 2.
    """
    skl = SortedKeyList(range(100), key=neg)
    result = skl.remove(50)
    assert result is None
    assert len(skl) == 99
    assert 50 not in skl

def test_remove_first_element_large_list():
    """Test removing first element from large list.
    
    Triggers the while loop and potentially pos += 2.
    """
    skl = SortedKeyList(range(100))
    result = skl.remove(0)
    assert result is None
    assert len(skl) == 99
    assert list(skl) == list(range(1, 100))

def test_remove_last_element_large_list():
    """Test removing last element from large list.
    
    This should trigger the while loop and pos += 2 logic.
    """
    skl = SortedKeyList(range(100))
    result = skl.remove(99)
    assert result is None
    assert len(skl) == 99
    assert list(skl) == list(range(100))[:99]

def test_remove_with_empty_list():
    """Test removal from empty list raises ValueError.
    
    This is a boundary case where _maxes is empty.
    """
    skl = SortedKeyList()
    with pytest.raises(ValueError, match='not in list'):
        skl.remove(42)

def test_remove_single_element_list():
    """Test removal from single element list.
    
    Boundary case where len(_keys) == 1.
    """
    skl = SortedKeyList([42])
    result = skl.remove(42)
    assert result is None
    assert len(skl) == 0
    assert list(skl) == []

def test_remove_two_element_list():
    """Test removal from two element list.
    
    Boundary case where len(_keys) == 2.
    """
    skl = SortedKeyList([1, 2])
    result = skl.remove(1)
    assert result is None
    assert len(skl) == 1
    assert list(skl) == [2]
    result = skl.remove(2)
    assert result is None
    assert len(skl) == 0
    assert list(skl) == []
