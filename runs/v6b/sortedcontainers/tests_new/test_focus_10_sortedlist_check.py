from sortedcontainers import SortedList
import pytest

def test_check_empty_list():
    """Test _check with empty list - tests boundary at load=4."""
    sl = SortedList()
    sl._check()
    assert sl._len == 0

def test_check_single_element():
    """Test _check with single element list."""
    sl = SortedList([1])
    sl._check()
    assert sl._len == 1

def test_check_load_boundary_three():
    """Test _check with exactly 3 elements (below load factor 4)."""
    sl = SortedList([3, 1, 2])
    sl._check()
    assert sl._len == 3
    assert sl == [1, 2, 3]

def test_check_load_boundary_four():
    """Test _check at load boundary - exactly 4 elements."""
    sl = SortedList([4, 3, 2, 1])
    sl._check()
    assert sl._len == 4
    assert sl == [1, 2, 3, 4]

def test_check_load_boundary_five():
    """Test _check with 5 elements (above load factor 4)."""
    sl = SortedList([5, 4, 3, 2, 1])
    sl._check()
    assert sl._len == 5
    assert sl == [1, 2, 3, 4, 5]

def test_check_multiple_sublists():
    """Test _check with multiple sublists to test sublist boundary checks."""
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8])
    sl._check()
    assert sl._len == 8

def test_check_index_structure():
    """Test _check with index - tests index leaf and branch nodes."""
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    sl._check()
    assert sl._len == 10

def test_check_after_update():
    """Test _check after update operation."""
    sl = SortedList([1, 3, 5])
    sl._check()
    sl.update([2, 4, 6])
    sl._check()
    assert sl._len == 6
    assert sl == [1, 2, 3, 4, 5, 6]

def test_check_with_duplicates():
    """Test _check with duplicate values."""
    sl = SortedList([1, 1, 2, 2, 3])
    sl._check()
    assert sl._len == 5
    assert sl == [1, 1, 2, 2, 3]

def test_check_negative_values():
    """Test _check with negative values."""
    sl = SortedList([-3, -1, 0, 1, 3])
    sl._check()
    assert sl._len == 5
    assert sl == [-3, -1, 0, 1, 3]

def test_check_large_list():
    """Test _check with larger list to test load factor."""
    sl = SortedList(range(100))
    sl._check()
    assert sl._len == 100
    assert sl == list(range(100))

def test_check_after_remove():
    """Test _check after remove operation."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl._check()
    sl.remove(3)
    sl._check()
    assert sl._len == 4
    assert sl == [1, 2, 4, 5]

def test_check_after_pop():
    """Test _check after pop operation."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl._check()
    sl.pop()
    sl._check()
    assert sl._len == 4
    assert sl == [1, 2, 3, 4]

def test_check_after_clear():
    """Test _check after clear operation."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl._check()
    sl.clear()
    sl._check()
    assert sl._len == 0

def test_check_after_mul():
    """Test _check after multiplication operation."""
    sl = SortedList([1, 2, 3])
    sl._check()
    sl *= 2
    sl._check()
    assert sl._len == 6
    assert sl == [1, 1, 2, 2, 3, 3]

def test_check_after_iadd():
    """Test _check after in-place addition."""
    sl = SortedList([1, 2, 3])
    sl._check()
    sl += [4, 5, 6]
    sl._check()
    assert sl._len == 6
    assert sl == [1, 2, 3, 4, 5, 6]

def test_check_with_key():
    """Test _check with key function."""
    sl = SortedList([3, 1, 2], key=lambda x: -x)
    sl._check()
    assert sl._len == 3
    assert sl == [3, 2, 1]

def test_check_after_index_operations():
    """Test _check after index and bisect operations."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl._check()
    sl.bisect_left(3)
    sl._check()
    sl.bisect_right(3)
    sl._check()
    assert sl._len == 5
    assert sl == [1, 2, 3, 4, 5]

def test_check_after_count():
    """Test _check after count operation."""
    sl = SortedList([1, 2, 2, 2, 3])
    sl._check()
    sl.count(2)
    sl._check()
    assert sl._len == 5

def test_check_after_index():
    """Test _check after index operation."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl._check()
    sl.index(3)
    sl._check()
    assert sl._len == 5
    assert sl == [1, 2, 3, 4, 5]

def test_check_after_iter():
    """Test _check after iteration."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl._check()
    list(sl)
    sl._check()
    assert sl._len == 5
    assert sl == [1, 2, 3, 4, 5]

def test_check_after_reversed():
    """Test _check after reversed operation."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl._check()
    list(reversed(sl))
    sl._check()
    assert sl._len == 5
    assert sl == [1, 2, 3, 4, 5]
