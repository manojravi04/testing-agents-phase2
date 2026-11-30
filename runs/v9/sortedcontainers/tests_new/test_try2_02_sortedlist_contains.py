"""Tests for SortedList.__contains__ focusing on unchecked lines."""
from sortedcontainers import SortedList


def test_contains_empty_via_init():
    """Test __contains__ with empty list created via init with empty iterable."""
    sl = SortedList([])
    assert 1 not in sl
    assert sl.__contains__(1) is False
    assert sl.__contains__(0) is False
    assert sl.__contains__(-1) is False


def test_contains_boundary_below():
    """Test __contains__ with value just below minimum."""
    sl = SortedList([10, 20, 30, 40, 50])
    assert 9 not in sl
    assert sl.__contains__(9) is False
    assert 8 not in sl
    assert sl.__contains__(8) is False


def test_contains_boundary_above():
    """Test __contains__ with value just above maximum."""
    sl = SortedList([10, 20, 30, 40, 50])
    assert 51 not in sl
    assert sl.__contains__(51) is False
    assert 52 not in sl
    assert sl.__contains__(52) is False


def test_contains_boundary_exact_min():
    """Test __contains__ with value exactly at minimum."""
    sl = SortedList([10, 20, 30, 40, 50])
    assert 10 in sl
    assert sl.__contains__(10) is True
    assert 11 not in sl


def test_contains_boundary_exact_max():
    """Test __contains__ with value exactly at maximum."""
    sl = SortedList([10, 20, 30, 40, 50])
    assert 50 in sl
    assert sl.__contains__(50) is True
    assert 51 not in sl


def test_contains_after_remove_all():
    """Test __contains__ after removing all elements."""
    sl = SortedList([1, 2, 3])
    sl.remove(1)
    sl.remove(2)
    sl.remove(3)
    assert 1 not in sl
    assert 2 not in sl
    assert 3 not in sl
    assert sl.__contains__(1) is False
    assert sl.__contains__(2) is False
    assert sl.__contains__(3) is False


def test_contains_large_list():
    """Test __contains__ with larger list."""
    sl = SortedList(range(1000))
    assert 500 in sl
    assert 0 in sl
    assert 999 in sl
    assert -1 not in sl
    assert 1000 not in sl
    assert sl.__contains__(500) is True
    assert sl.__contains__(0) is True
    assert sl.__contains__(999) is True


def test_contains_after_multiple_operations():
    """Test __contains__ after sequence of add, update, remove."""
    sl = SortedList([5, 3, 1])
    sl.update([4, 2])
    sl.add(6)
    sl.remove(1)
    assert 2 in sl
    assert 3 in sl
    assert 4 in sl
    assert 5 in sl
    assert 6 in sl
    assert 1 not in sl
    assert 0 not in sl
    assert 7 not in sl
    assert sl.__contains__(2) is True
    assert sl.__contains__(3) is True
    assert sl.__contains__(4) is True
    assert sl.__contains__(5) is True
    assert sl.__contains__(6) is True
    assert sl.__contains__(1) is False
    assert sl.__contains__(0) is False
    assert sl.__contains__(7) is False


def test_contains_empty_string_list():
    """Test __contains__ with string values."""
    sl = SortedList([""])
    assert "" in sl
    assert sl.__contains__( "") is True
    assert "a" not in sl
    assert sl.__contains__("a") is False


def test_contains_after_clear():
    """Test __contains__ after clearing list."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.clear()
    assert 1 not in sl
    assert 2 not in sl
    assert 3 not in sl
    assert 4 not in sl
    assert 5 not in sl
    assert sl.__contains__(1) is False
    assert sl.__contains__(2) is False
    assert sl.__contains__(3) is False
    assert sl.__contains__(4) is False
    assert sl.__contains__(5) is False


def test_contains_with_duplicates():
    """Test __contains__ with duplicate values - should return True if present."""
    sl = SortedList([1, 1, 1, 2, 2, 3])
    assert 1 in sl
    assert 2 in sl
    assert 3 in sl
    assert 0 not in sl
    assert 4 not in sl
    assert sl.__contains__(1) is True
    assert sl.__contains__(2) is True
    assert sl.__contains__(3) is True
    assert sl.__contains__(0) is False
    assert sl.__contains__(4) is False


def test_contains_negative_boundary():
    """Test __contains__ with negative values at boundaries."""
    sl = SortedList([-100, -50, 0, 50, 100])
    assert -100 in sl
    assert sl.__contains__(-100) is True
    assert -101 not in sl
    assert sl.__contains__(-101) is False
    assert 100 in sl
    assert sl.__contains__(100) is True
    assert 101 not in sl
    assert sl.__contains__(101) is False