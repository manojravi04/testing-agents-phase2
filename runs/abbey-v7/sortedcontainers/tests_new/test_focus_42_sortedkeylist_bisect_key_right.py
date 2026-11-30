from sortedcontainers import SortedKeyList
from operator import neg

def test_key_larger_than_all_elements():
    """Test key larger than all elements returns list length."""
    sl = SortedKeyList([1, 2, 3], key=neg)
    result = sl.bisect_key_right(4)
    assert result == 0

def test_key_smaller_than_all_elements():
    """Test key smaller than all elements returns list length."""
    sl = SortedKeyList([1, 2, 3], key=neg)
    result = sl.bisect_key_right(0)
    assert result == 3

def test_single_element_list():
    """Test with single element list."""
    sl = SortedKeyList([5], key=neg)
    result = sl.bisect_key_right(5)
    assert result == 1

def test_insert_at_beginning():
    """Test inserting at the beginning of the list."""
    sl = SortedKeyList([1, 2, 3], key=neg)
    result = sl.bisect_key_right(4)
    assert result == 0

def test_insert_at_end():
    """Test inserting at the end of the list."""
    sl = SortedKeyList([1, 2, 3], key=neg)
    result = sl.bisect_key_right(0)
    assert result == 3

def test_insert_after_multiple_duplicates():
    """Test inserting after multiple duplicate keys."""
    sl = SortedKeyList([2, 2, 2, 3], key=neg)
    result = sl.bisect_key_right(2)
    assert result == 4

def test_empty_list_with_key_function():
    """Test empty list with custom key function."""
    sl = SortedKeyList(key=lambda x: x * 2)
    result = sl.bisect_key_right(10)
    assert result == 0
