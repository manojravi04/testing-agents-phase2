from sortedcontainers.sortedlist import SortedList


def test_bisect_left_empty():
    """bisect_left on empty list should return 0, not 1.

    When the sorted list is empty, the insertion point for any value is 0.
    """
    sl = SortedList()
    assert sl.bisect_left(0) == 0
    assert sl.bisect_left(100) == 0
    assert sl.bisect_left(-1) == 0




























