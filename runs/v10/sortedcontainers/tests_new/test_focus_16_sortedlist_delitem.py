from sortedcontainers import SortedList

def test_delitem_single_index():
    """Test single index deletion (non-slice).
    
    This tests the else branch at the end of the function.
    """
    sl = SortedList([1, 2, 3, 4, 5])
    del sl[2]
    assert list(sl) == [1, 2, 4, 5]
