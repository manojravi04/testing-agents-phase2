from sortedcontainers import SortedList


def test_bisect_left_empty_list():
    """Test bisect_left on an empty list - should return 0 to insert at beginning."""
    sl = SortedList()
    # Empty list: insertion point is 0 (beginning)
    assert sl.bisect_left(100) == 0
    assert sl.bisect_left(-1) == 0
    assert sl.bisect_left(0) == 0


def test_bisect_left_single_element():
    """Test bisect_left with a single element list."""
    sl = SortedList([5])
    # Insert before the element
    assert sl.bisect_left(3) == 0
    # Insert at the same position as existing element (left of it)
    assert sl.bisect_left(5) == 0
    # Insert after the element
    assert sl.bisect_left(7) == 1


def test_bisect_left_multiple_elements():
    """Test bisect_left with multiple elements."""
    sl = SortedList([1, 3, 5, 7, 9])
    # Insert at beginning
    assert sl.bisect_left(0) == 0
    # Insert between elements
    assert sl.bisect_left(2) == 1
    assert sl.bisect_left(4) == 2
    assert sl.bisect_left(6) == 3
    assert sl.bisect_left(8) == 4
    # Insert at end
    assert sl.bisect_left(10) == 5
    # Insert at existing element position (left of it)
    assert sl.bisect_left(5) == 2
    assert sl.bisect_left(7) == 3


def test_bisect_left_with_duplicates():
    """Test bisect_left with duplicate values in the list."""
    sl = SortedList([1, 3, 5, 5, 5, 7])
    # Insert before all existing 5s
    assert sl.bisect_left(5) == 2
    # Insert after all 5s
    assert sl.bisect_left(6) == 5
    assert sl.bisect_left(7) == 6


def test_bisect_left_with_negative_values():
    """Test bisect_left with negative values."""
    sl = SortedList([-5, -2, 0, 3, 7])
    # Insert at beginning
    assert sl.bisect_left(-10) == 0
    # Insert between negatives
    assert sl.bisect_left(-3) == 1
    # Insert at zero position
    assert sl.bisect_left(-1) == 2
    # Insert at end
    assert sl.bisect_left(10) == 5


def test_bisect_left_with_strings():
    """Test bisect_left with string values."""
    sl = SortedList(['a', 'b', 'c', 'd'])
    # Insert before all
    assert sl.bisect_left('') == 0
    # Insert at beginning
    assert sl.bisect_left('a') == 0
    # Insert between
    assert sl.bisect_left('b') == 1
    assert sl.bisect_left('c') == 2
    # Insert at end
    assert sl.bisect_left('e') == 4


def test_bisect_left_after_add():
    """Test bisect_left after adding values."""
    sl = SortedList()
    sl.add(10)
    assert sl.bisect_left(5) == 0
    assert sl.bisect_left(10) == 0
    assert sl.bisect_left(15) == 1
    
    sl.add(5)
    assert sl.bisect_left(5) == 0
    assert sl.bisect_left(10) == 1
    
    sl.add(15)
    assert sl.bisect_left(5) == 0
    assert sl.bisect_left(10) == 1
    assert sl.bisect_left(15) == 2
    assert sl.bisect_left(20) == 3


def test_bisect_left_after_update():
    """Test bisect_left after update with multiple values."""
    sl = SortedList()
    sl.update([10, 5, 15, 3, 7])
    # After update, list should be [3, 5, 7, 10, 15]
    assert sl.bisect_left(3) == 0
    assert sl.bisect_left(5) == 1
    assert sl.bisect_left(7) == 2
    assert sl.bisect_left(10) == 3
    assert sl.bisect_left(15) == 4
    assert sl.bisect_left(0) == 0
    assert sl.bisect_left(20) == 5