from operator import neg
import pytest
from sortedcontainers import SortedKeyList

def test_remove_from_empty_list():
    """Remove from empty list should raise ValueError."""
    skl = SortedKeyList()
    with pytest.raises(ValueError, match='not in list'):
        skl.remove(42)

def test_remove_single_element_list():
    """Remove the only element from a single-element list."""
    skl = SortedKeyList([10])
    assert skl.remove(10) is None
    assert len(skl) == 0
    assert list(skl) == []

def test_remove_first_element():
    """Remove the first element from a list."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    result = skl.remove(1)
    assert result is None
    assert len(skl) == 4
    assert list(skl) == [2, 3, 4, 5]

def test_remove_last_element():
    """Remove the last element from a list."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    result = skl.remove(5)
    assert result is None
    assert len(skl) == 4
    assert list(skl) == [1, 2, 3, 4]

def test_remove_with_key_function():
    """Remove element using key function (neg)."""
    skl = SortedKeyList([1, 2, 3, 4, 5], key=neg)
    assert list(skl) == [5, 4, 3, 2, 1]
    result = skl.remove(5)
    assert result is None
    assert len(skl) == 4
    assert list(skl) == [4, 3, 2, 1]

def test_remove_middle_element():
    """Remove an element in the middle of the list."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    result = skl.remove(3)
    assert result is None
    assert len(skl) == 4
    assert list(skl) == [1, 2, 4, 5]

def test_remove_nonexistent_value():
    """Remove a value not in the list should raise ValueError."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    with pytest.raises(ValueError, match='not in list'):
        skl.remove(0)
    with pytest.raises(ValueError, match='not in list'):
        skl.remove(10)
    assert len(skl) == 5
    assert list(skl) == [1, 2, 3, 4, 5]

def test_remove_negative_value():
    """Remove a negative value from a list containing negatives."""
    skl = SortedKeyList([-5, -3, -1, 0, 2, 4])
    result = skl.remove(-3)
    assert result is None
    assert len(skl) == 5
    assert list(skl) == [-5, -1, 0, 2, 4]

def test_remove_after_multiple_adds():
    """Remove element after multiple add operations."""
    skl = SortedKeyList()
    skl.add(10)
    skl.add(5)
    skl.add(15)
    skl.add(1)
    skl.add(20)
    assert list(skl) == [1, 5, 10, 15, 20]
    result = skl.remove(10)
    assert result is None
    assert len(skl) == 4
    assert list(skl) == [1, 5, 15, 20]

def test_remove_with_key_and_large_list():
    """Test removal with key function on a large list.
    
    This exercises the bisect logic with multiple sublists.
    """
    skl = SortedKeyList(range(150), key=neg)
    assert list(skl) == list(range(150))[::-1]
    result = skl.remove(75)
    assert result is None
    assert len(skl) == 149
    expected = list(range(150))[::-1]
    expected.remove(75)
    assert list(skl) == expected

def test_remove_boundary_values():
    """Test removal at boundary values (0, 1, 2 elements)."""
    skl = SortedKeyList([1])
    assert list(skl) == [1]
    skl.remove(1)
    assert len(skl) == 0
    assert list(skl) == []
    skl = SortedKeyList([1, 2])
    assert list(skl) == [1, 2]
    skl.remove(1)
    assert len(skl) == 1
    assert list(skl) == [2]
