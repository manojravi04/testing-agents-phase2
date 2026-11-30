from sortedcontainers import SortedList

def test_delitem_slice_middle():
    """Test deleting from the middle of the list.
    
    This tests the optimization path when 0 < start and stop < self._len.
    When the optimization is NOT triggered, items are deleted one by one.
    """
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    del sl[1:4]
    assert list(sl) == ['a', 'e']
    sl._check()

def test_delitem_slice_with_step():
    """Test deleting with step > 1.
    
    This tests that step != 1 bypasses the optimization path.
    """
    sl = SortedList(['a', 'b', 'c', 'd', 'e', 'f', 'g'])
    del sl[0:7:2]
    assert list(sl) == ['b', 'd', 'f']
    sl._check()

def test_delitem_slice_with_negative_step():
    """Test deleting with negative step.
    
    This tests that step < 0 bypasses the optimization path.
    """
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    del sl[::-1]
    assert list(sl) == []
    sl._check()

def test_delitem_slice_empty():
    """Test deleting with an empty slice.
    
    This tests edge case where start == stop.
    """
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    del sl[3:3]
    assert list(sl) == ['a', 'b', 'c', 'd', 'e']
    sl._check()

def test_delitem_slice_entire_list():
    """Test deleting the entire list.
    
    This tests start == 0 and stop == self._len together.
    """
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    del sl[:]
    assert list(sl) == []
    sl._check()

def test_delitem_slice_single_element():
    """Test deleting a single element with slice.
    
    This tests start < stop with step == 1.
    """
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    del sl[2:3]
    assert list(sl) == ['a', 'b', 'd', 'e']
    sl._check()

def test_delitem_slice_small_optimization():
    """Test small slice deletion that triggers optimization.
    
    This tests the optimization path when self._len <= 8 * (stop - start).
    """
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    del sl[1:4]
    assert list(sl) == ['a', 'e']
    sl._check()

def test_delitem_slice_large_no_optimization():
    """Test large slice deletion that may not trigger optimization.
    
    This tests when self._len > 8 * (stop - start).
    """
    sl = SortedList(range(100))
    del sl[10:20]
    expected = list(range(100))
    expected = expected[:10] + expected[20:]
    assert list(sl) == expected
    sl._check()
