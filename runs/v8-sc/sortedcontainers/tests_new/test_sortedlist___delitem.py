"""Tests for SortedList.__delitem__ bugs.

Each test checks one of the following documented behaviors:
# line 788: reached by del sl[start:stop] with step==1; documented: should optimize when step==1
# line 791: reached by del sl[start:stop] with step==1 and start>0 and stop<len; documented: should optimize when len <= 8*(stop-start)
# line 803: reached by del sl[start:stop] with negative step; documented: should reverse iteration order
"""

from sortedcontainers.sortedlist import SortedList




















def test_delitem_slice_boundary_stop():
    """Test deleting to end of list.
    
    Tests the case where stop == len.
    """
    sl = SortedList(range(10))
    del sl[2:]
    assert list(sl) == [0, 1]








