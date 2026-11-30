"""Additional edge case tests for SortedList."""

from sortedcontainers import SortedList


def test_bisect_left_empty_list():
    """bisect_left on empty list should return 0, not 1."""
    sl = SortedList()
    result = sl.bisect_left(100)
    assert result == 0, f"Expected 0 for empty list, got {result}"


def test_bisect_right_empty_list():
    """bisect_right on empty list should return 0."""
    sl = SortedList()
    result = sl.bisect_right(100)
    assert result == 0, f"Expected 0 for empty list, got {result}"


def test_bisect_left_single_element():
    """bisect_left with single element."""
    sl = SortedList([5])
    result = sl.bisect_left(5)
    assert result == 0, f"Expected 0 for value 5 in [5], got {result}"


def test_bisect_right_single_element():
    """bisect_right with single element."""
    sl = SortedList([5])
    result = sl.bisect_right(5)
    assert result == 1, f"Expected 1 for value 5 in [5], got {result}"


def test_bisect_left_boundary():
    """bisect_left at boundaries."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl.bisect_left(0) == 0
    assert sl.bisect_left(1) == 0
    assert sl.bisect_left(6) == 5
    assert sl.bisect_left(3) == 2


def test_bisect_right_boundary():
    """bisect_right at boundaries."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl.bisect_right(0) == 0
    assert sl.bisect_right(1) == 1
    assert sl.bisect_right(5) == 5
    assert sl.bisect_right(6) == 5


def test_count_empty_list():
    """count on empty list should return 0."""
    sl = SortedList()
    assert sl.count(100) == 0


def test_index_empty_list():
    """index on empty list should raise ValueError."""
    sl = SortedList()
    try:
        sl.index(100)
        assert False, "Expected ValueError"
    except ValueError:
        pass


def test_pop_empty_list():
    """pop on empty list should raise IndexError."""
    sl = SortedList()
    try:
        sl.pop()
        assert False, "Expected IndexError"
    except IndexError:
        pass


def test_pop_index_0():
    """pop(0) should remove first element."""
    sl = SortedList([1, 2, 3])
    result = sl.pop(0)
    assert result == 1, f"Expected 1, got {result}"
    assert list(sl) == [2, 3]


def test_pop_index_negative():
    """pop(-1) should remove last element."""
    sl = SortedList([1, 2, 3])
    result = sl.pop(-1)
    assert result == 3, f"Expected 3, got {result}"
    assert list(sl) == [1, 2]


def test_pop_index_out_of_range():
    """pop with out of range index should raise IndexError."""
    sl = SortedList([1, 2, 3])
    try:
        sl.pop(10)
        assert False, "Expected IndexError"
    except IndexError:
        pass


def test_index_with_start_stop():
    """index with start and stop parameters."""
    sl = SortedList([1, 2, 2, 3, 4])
    assert sl.index(2, 1, 3) == 1
    assert sl.index(2, 0, 4) == 1


def test_index_value_not_in_range():
    """index with value outside start/stop range should raise ValueError."""
    sl = SortedList([1, 2, 3, 4, 5])
    try:
        sl.index(1, 2, 4)  # 1 is not in range [2, 4)
        assert False, "Expected ValueError"
    except ValueError:
        pass
