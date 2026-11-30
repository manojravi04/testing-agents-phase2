# Bug plan:
# line 1415: start -= _len -> should be += _len (negative start conversion)
# line 1441: stop -= 1 -> should be stop -= 0 (stop should remain as-is for inclusive range)
# line 1422: stop -= _len -> should be += _len (negative stop conversion)

from sortedcontainers.sortedlist import SortedList
import pytest










def test_index_stop_inclusive():
    """Test that stop parameter is inclusive (not exclusive like Python slicing).
    
    From documentation: Index must be between start and stop.
    """
    sl = SortedList([0, 1, 2, 3, 4])
    # stop=2 should include index 2 (value 2)
    assert sl.index(2, start=0, stop=2) == 2






















