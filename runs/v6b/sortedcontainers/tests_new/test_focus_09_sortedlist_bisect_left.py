from sortedcontainers import SortedList


def test_bisect_left_empty_list():
    """Test bisect_left on an empty sorted list.
    
    For an empty list, any value should be inserted at index 0 (the first position).
    This tests the edge case where _maxes is empty.
    """
    sl = SortedList()
    # Empty list: any value should go at index 0
    assert sl.bisect_left(-100) == 0
    assert sl.bisect_left(0) == 0
    assert sl.bisect_left(100) == 0


def test_bisect_left_single_element():
    """Test bisect_left with a single element list.
    
    Value smaller than element: index 0
    Value equal to element: index 0 (left of existing)
    Value larger than element: index 1
    """
    sl = SortedList([5])
    # Value smaller than 5 should return 0
    assert sl.bisect_left(3) == 0
    # Value equal to 5 should return 0 (left of existing value)
    assert sl.bisect_left(5) == 0
    # Value larger than 5 should return 1
    assert sl.bisect_left(7) == 1


def test_bisect_left_multiple_elements():
    """Test bisect_left with multiple elements.
    
    Sorted list: [1, 3, 5, 7, 9]
    - bisect_left(0) = 0 (before first)
    - bisect_left(1) = 0 (left of existing 1)
    - bisect_left(2) = 1 (between 1 and 3)
    - bisect_left(3) = 1 (left of existing 3)
    - bisect_left(5) = 2 (left of existing 5)
    - bisect_left(10) = 5 (after last)
    """
    sl = SortedList([1, 3, 5, 7, 9])
    assert sl.bisect_left(0) == 0
    assert sl.bisect_left(1) == 0
    assert sl.bisect_left(2) == 1
    assert sl.bisect_left(3) == 1
    assert sl.bisect_left(4) == 2
    assert sl.bisect_left(5) == 2
    assert sl.bisect_left(6) == 3
    assert sl.bisect_left(7) == 3
    assert sl.bisect_left(8) == 4
    assert sl.bisect_left(9) == 4
    assert sl.bisect_left(10) == 5


def test_bisect_left_with_duplicates():
    """Test bisect_left with duplicate values.
    
    Sorted list: [1, 2, 2, 3, 3, 3, 4]
    bisect_left returns the leftmost position before any existing value.
    """
    sl = SortedList([1, 2, 2, 3, 3, 3, 4])
    # Left of first 2 (which is at index 1)
    assert sl.bisect_left(2) == 1
    # Left of first 3 (which is at index 3)
    assert sl.bisect_left(3) == 3
    # Left of first 4 (which is at index 6)
    assert sl.bisect_left(4) == 6


def test_bisect_left_negative_values():
    """Test bisect_left with negative values.
    
    Sorted list: [-5, -2, 0, 3, 7]
    """
    sl = SortedList([-5, -2, 0, 3, 7])
    # Before all
    assert sl.bisect_left(-10) == 0
    # Left of -5
    assert sl.bisect_left(-5) == 0
    # Between -5 and -2
    assert sl.bisect_left(-3) == 1
    # Left of 0
    assert sl.bisect_left(0) == 2
    # After all
    assert sl.bisect_left(10) == 5


def test_bisect_left_after_add():
    """Test bisect_left after adding values.
    
    Start empty, add values, then test bisect_left.
    """
    sl = SortedList()
    sl.add(10)
    sl.add(5)
    sl.add(15)
    # List is now [5, 10, 15]
    assert sl.bisect_left(0) == 0
    assert sl.bisect_left(5) == 0
    assert sl.bisect_left(7) == 1
    assert sl.bisect_left(10) == 1
    assert sl.bisect_left(12) == 2
    assert sl.bisect_left(15) == 2
    assert sl.bisect_left(20) == 3


def test_bisect_left_strings():
    """Test bisect_left with string values.
    
    Sorted list: ['a', 'c', 'e', 'g']
    """
    sl = SortedList(['a', 'c', 'e', 'g'])
    # Before all
    assert sl.bisect_left('') == 0
    # Left of 'a'
    assert sl.bisect_left('a') == 0
    # Between 'a' and 'c'
    assert sl.bisect_left('b') == 1
    # Left of 'c'
    assert sl.bisect_left('c') == 1
    # Left of 'e'
    assert sl.bisect_left('e') == 2
    # After all
    assert sl.bisect_left('h') == 4