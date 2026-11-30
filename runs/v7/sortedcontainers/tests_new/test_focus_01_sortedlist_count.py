from sortedcontainers import SortedList

def test_count_single_value():
    """Test count with single value in list."""
    sl = SortedList([1])
    assert sl.count(1) == 1

def test_count_multiple_occurrences():
    """Test count with multiple occurrences of same value."""
    sl = SortedList([1, 2, 2, 3, 3, 3, 4, 4, 4, 4])
    assert sl.count(3) == 3
    assert sl.count(4) == 4
    assert sl.count(2) == 2
    assert sl.count(1) == 1
    assert sl.count(5) == 0

def test_count_all_same_values():
    """Test count when all values are the same."""
    sl = SortedList([5, 5, 5, 5, 5])
    assert sl.count(5) == 5
    assert sl.count(6) == 0
    assert sl.count(4) == 0

def test_count_after_add():
    """Test count after adding values."""
    sl = SortedList()
    sl.add(1)
    sl.add(2)
    sl.add(2)
    sl.add(3)
    assert sl.count(2) == 2
    assert sl.count(1) == 1
    assert sl.count(3) == 1

def test_count_after_update():
    """Test count after update with multiple values."""
    sl = SortedList([1, 3, 5])
    sl.update([2, 2, 4, 4, 4])
    assert sl.count(4) == 3
    assert sl.count(2) == 2
    assert sl.count(1) == 1
    assert sl.count(5) == 1

def test_count_negative_values():
    """Test count with negative values."""
    sl = SortedList([-5, -5, -3, 0, 0, 0, 2, 2])
    assert sl.count(-5) == 2
    assert sl.count(0) == 3
    assert sl.count(-10) == 0
    assert sl.count(10) == 0
