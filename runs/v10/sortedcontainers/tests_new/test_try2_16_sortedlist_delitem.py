from sortedcontainers import SortedList

def test_delitem_slice_step_two_start_stop_boundary():
    """Test slice deletion with step=2 at list boundaries.
    
    Tests that step != 1 uses general deletion path regardless of boundaries.
    """
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    del sl[::2]
    assert list(sl) == [2, 4, 6, 8, 10]

def test_delitem_slice_step_negative_one():
    """Test slice deletion with step=-1.
    
    Tests that negative steps use general deletion path with index reversal.
    """
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    del sl[::-1]
    assert list(sl) == []
