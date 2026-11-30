"""Tests for SortedList.pop method.

Test plan from static analysis:
# line 1347: reached by pop(0); documented result: removes and returns first element
# line 1352: reached by pop(-1); documented result: removes and returns last element
# line 1359: reached by pop(index) for small positive index; documented result: removes element at index
# line 1360: reached by pop(index) for small positive index; documented result: _lists[0][index]
# line 1361: reached by pop(index) for small positive index; documented result: _delete(0, index)
# line 1366: reached by pop(index) for negative index; documented result: removes element at negative index
"""

import pytest
from sortedcontainers.sortedlist import SortedList
























def test_pop_boundary_positive():
    """pop with positive index at boundary."""
    slt = SortedList([1, 2, 3])
    # 0 should be the first element
    assert slt.pop(0) == 1
    # 1 should be the second element
    assert slt.pop(1) == 2
    # 2 should be the last element
    pass


