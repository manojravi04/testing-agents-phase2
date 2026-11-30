# Test plan for SortedList.bisect_left bugs:
# line 1187: return 1 - reached when _maxes is empty (empty list); documented: should return 0 (first position for empty list, like bisect module)

from sortedcontainers.sortedlist import SortedList
import pytest


def test_bisect_left_empty_list():
    """Return an index to insert `value` in the sorted list.

    If the `value` is already present, the insertion point will be before
    (to the left of) any existing values.

    Similar to the `bisect` module in the standard library.

    Runtime complexity: `O(log(n))` -- approximate.

    >>> sl = SortedList([10, 11, 12, 13, 14])
    >>> sl.bisect_left(12)
    2

    :param value: insertion index of value in sorted list
    :return: index

    """
    # When list is empty, bisect_left should return 0 (first position)
    sl = SortedList()
    assert sl.bisect_left(5) == 0


def test_bisect_left_empty_list_any_value():
    """Test bisect_left on empty list with different values."""
    sl = SortedList()
    assert sl.bisect_left(0) == 0
    assert sl.bisect_left(-100) == 0
    assert sl.bisect_left(1000) == 0


















