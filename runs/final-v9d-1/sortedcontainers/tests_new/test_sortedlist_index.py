# Test plan for SortedList.index bugs:
# line 1441: stop -= 1 -> should be stop -= 0 (keep stop as exclusive bound)
# line 1414: if start < 0: -> probably correct (0 elsewhere)
# line 1417: start = 0 -> probably correct (0 elsewhere)

from sortedcontainers import SortedList
import pytest














def test_index_negative_stop_boundary():
    """Index with negative stop should exclude the stop index.
    
    From docs: "Negative indices are supported."
    """
    sl = SortedList([1, 2, 3, 4, 5])
    # value 3 is at index 2, stop=-2 means index 3 (exclusive)
    with pytest.raises(ValueError):
        sl.index(3, stop=-2)






