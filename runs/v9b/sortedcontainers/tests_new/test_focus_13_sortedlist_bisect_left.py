from sortedcontainers import SortedList

def test_bisect_left_single_element():
    """Test bisect_left on list with single element at various positions."""
    sl = SortedList([5])
    result = sl.bisect_left(3)
    assert result == 0
    result = sl.bisect_left(5)
    assert result == 0
    result = sl.bisect_left(7)
    assert result == 1

def test_bisect_left_multiple_elements():
    """Test bisect_left on list with multiple elements at various positions."""
    sl = SortedList([1, 3, 5, 7, 9])
    result = sl.bisect_left(1)
    assert result == 0
    result = sl.bisect_left(3)
    assert result == 1
    result = sl.bisect_left(4)
    assert result == 2
    result = sl.bisect_left(10)
    assert result == 5

def test_bisect_left_with_duplicates():
    """Test bisect_left with duplicate values - should return leftmost position.
    
    If value is already present, insertion point is before any existing values.
    """
    sl = SortedList([1, 2, 2, 3, 4])
    result = sl.bisect_left(2)
    assert result == 1
    result = sl.bisect_left(1)
    assert result == 0
    result = sl.bisect_left(3)
    assert result == 3
    result = sl.bisect_left(5)
    assert result == 5

def test_bisect_left_after_add():
    """Test bisect_left after adding elements to empty list."""
    sl = SortedList()
    sl.add(5)
    result = sl.bisect_left(5)
    assert result == 0
    sl.add(3)
    result = sl.bisect_left(3)
    assert result == 0
    result = sl.bisect_left(5)
    assert result == 1
    sl.add(1)
    result = sl.bisect_left(1)
    assert result == 0
    result = sl.bisect_left(2)
    assert result == 1
    result = sl.bisect_left(4)
    assert result == 2

def test_bisect_left_negative_values():
    """Test bisect_left with negative values."""
    sl = SortedList([-5, -3, -1, 1, 3, 5])
    result = sl.bisect_left(-5)
    assert result == 0
    result = sl.bisect_left(-4)
    assert result == 1
    result = sl.bisect_left(0)
    assert result == 3
    result = sl.bisect_left(-10)
    assert result == 0
    result = sl.bisect_left(10)
    assert result == 6

def test_bisect_left_strings():
    """Test bisect_left with string values."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    result = sl.bisect_left('a')
    assert result == 0
    result = sl.bisect_left('c')
    assert result == 2
    result = sl.bisect_left('b')
    assert result == 1
    result = sl.bisect_left('f')
    assert result == 5
    result = sl.bisect_left('')
    assert result == 0
