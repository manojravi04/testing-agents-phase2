import pytest
from sortedcontainers.sortedlist import SortedList




def test_count_single_value():
    """
    Test count on single value.
    From documentation: count returns number of occurrences.
    """
    sl = SortedList([1, 1, 1])
    assert sl.count(1) == 3


def test_count_multiple_values():
    """
    Test count with multiple distinct values.
    From documentation: count returns number of occurrences.
    """
    sl = SortedList([1, 2, 3])
    assert sl.count(1) == 1
    assert sl.count(2) == 1
    assert sl.count(3) == 1


def test_count_value_not_in_list():
    """
    Test count when value is not in list.
    From documentation: count returns number of occurrences.
    """
    sl = SortedList([1, 2, 3])
    assert sl.count(5) == 0


def test_count_with_duplicates():
    """
    Test count with duplicate values.
    From documentation: count returns number of occurrences.
    """
    sl = SortedList([1, 2, 2, 3, 3, 3, 4, 4, 4, 4])
    assert sl.count(3) == 3
    assert sl.count(4) == 4


def test_count_negative_value():
    """
    Test count with negative values.
    From documentation: count returns number of occurrences.
    """
    sl = SortedList([-5, -3, -1, 0, 1, 3, 5])
    assert sl.count(-3) == 1


def test_count_float_values():
    """
    Test count with float values.
    From documentation: count returns number of occurrences.
    """
    sl = SortedList([1.5, 2.5, 2.5, 3.5])
    assert sl.count(2.5) == 2
























def test_index_negative_indices():
    """
    Test index with negative start/stop.
    From documentation: negative indices are supported.
    """
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl.index(4, -5, -1) == 3
    assert sl.index(3, -5, -2) == 2


def test_imul_multiplication():
    """
    Test multiplication of sorted list.
    From documentation: sl *= 10_000_000 works.
    """
    sl = SortedList(['e', 'a', 'c', 'd', 'b'])
    sl *= 3
    assert len(sl) == 15
    assert sl.count('c') == 3












