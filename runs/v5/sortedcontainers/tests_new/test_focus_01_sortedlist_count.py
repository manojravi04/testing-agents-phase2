from sortedcontainers import SortedList

def test_count_min_value():
    """Test count for minimum value in list."""
    sl = SortedList([1, 1, 2, 3])
    assert sl.count(1) == 2

def test_count_middle_value():
    """Test count for value in middle of list."""
    sl = SortedList([1, 2, 2, 2, 3])
    assert sl.count(2) == 3

def test_count_with_duplicates():
    """Test count with multiple duplicate groups."""
    sl = SortedList([1, 2, 2, 3, 3, 3, 4, 4, 4, 4])
    assert sl.count(1) == 1
    assert sl.count(2) == 2
    assert sl.count(3) == 3
    assert sl.count(4) == 4

def test_count_single_element():
    """Test count on list with single element."""
    sl = SortedList([5])
    assert sl.count(5) == 1
    assert sl.count(6) == 0

def test_count_after_additions():
    """Test count after adding values."""
    sl = SortedList([1, 3])
    sl.add(2)
    sl.add(2)
    assert sl.count(2) == 2
    assert sl.count(1) == 1
    assert sl.count(3) == 1

def test_count_with_negative_values():
    """Test count with negative values."""
    sl = SortedList([-3, -2, -2, -1])
    assert sl.count(-2) == 2
    assert sl.count(-3) == 1
    assert sl.count(-1) == 1

def test_count_with_floats():
    """Test count with float values."""
    sl = SortedList([1.5, 2.5, 2.5, 3.5])
    assert sl.count(2.5) == 2
    assert sl.count(1.5) == 1
    assert sl.count(3.5) == 1

def test_count_all_same_values():
    """Test count when all values are the same."""
    sl = SortedList([7, 7, 7, 7])
    assert sl.count(7) == 4
