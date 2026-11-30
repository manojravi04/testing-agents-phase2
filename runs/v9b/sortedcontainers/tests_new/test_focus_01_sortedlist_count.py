from sortedcontainers import SortedList


def test_count_empty_list():
    """Test count on empty list - exercises 'if not _maxes' line."""
    sl = SortedList()
    assert sl.count(1) == 0


def test_count_single_value():
    """Test count with a single value in the list."""
    sl = SortedList([1, 2, 3])
    assert sl.count(2) == 1


def test_count_multiple_occurrences():
    """Test count with multiple occurrences of the same value."""
    sl = SortedList([1, 2, 2, 3, 3, 3, 4])
    assert sl.count(3) == 3


def test_count_value_not_in_list():
    """Test count when value is not in the list."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl.count(10) == 0


def test_count_all_same_values():
    """Test count when all values are the same."""
    sl = SortedList([5, 5, 5, 5, 5])
    assert sl.count(5) == 5


def test_count_with_duplicates():
    """Test count with multiple duplicate values."""
    sl = SortedList([1, 1, 1, 2, 2, 3, 3, 3, 3])
    assert sl.count(1) == 3
    assert sl.count(2) == 2
    assert sl.count(3) == 4


def test_count_after_add():
    """Test count after adding values."""
    sl = SortedList([1, 2, 3])
    sl.add(2)
    sl.add(2)
    assert sl.count(2) == 3


def test_count_after_update():
    """Test count after updating with multiple values."""
    sl = SortedList([1, 3, 5])
    sl.update([2, 2, 2, 4])
    assert sl.count(2) == 3


def test_count_with_zero():
    """Test count with zero as value."""
    sl = SortedList([0, 0, 0, 1, 2])
    assert sl.count(0) == 3


def test_count_with_negative():
    """Test count with negative values."""
    sl = SortedList([-3, -2, -2, -1, 0])
    assert sl.count(-2) == 2


def test_count_boundary_value():
    """Test count at boundary - value equals first element."""
    sl = SortedList([1, 1, 1, 2, 3])
    assert sl.count(1) == 3


def test_count_boundary_value_end():
    """Test count at boundary - value equals last element."""
    sl = SortedList([1, 2, 3, 3, 3])
    assert sl.count(3) == 3


def test_count_large_list():
    """Test count with larger list."""
    sl = SortedList([1] * 100 + [2] * 50 + [3] * 25)
    assert sl.count(1) == 100
    assert sl.count(2) == 50
    assert sl.count(3) == 25


def test_count_after_remove():
    """Test count after removing some values."""
    sl = SortedList([1, 1, 1, 2, 2, 2, 3, 3, 3])
    sl.remove(2)
    sl.remove(2)
    assert sl.count(2) == 1


def test_count_with_floats():
    """Test count with float values."""
    sl = SortedList([1.5, 1.5, 2.0, 2.0, 2.0])
    assert sl.count(2.0) == 3


def test_count_with_strings():
    """Test count with string values."""
    sl = SortedList(['a', 'a', 'b', 'b', 'b', 'c'])
    assert sl.count('a') == 2
    assert sl.count('b') == 3
    assert sl.count('c') == 1