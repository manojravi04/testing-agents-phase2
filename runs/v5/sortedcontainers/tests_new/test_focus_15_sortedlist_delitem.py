from sortedcontainers import SortedList


def test_delitem_single_index():
    """Test deleting a single element by index."""
    sl = SortedList('abcde')
    del sl[2]
    assert sl == SortedList(['a', 'b', 'd', 'e'])


def test_delitem_slice_full_range():
    """Test deleting entire list with slice (start=0 or stop=len)."""
    sl = SortedList('abcde')
    del sl[:]
    assert sl == SortedList([])


def test_delitem_slice_partial_range():
    """Test deleting partial slice where start != 0 and stop != len."""
    sl = SortedList('abcde')
    del sl[1:4]
    # Removes 'b', 'c', 'd' (indices 1,2,3), leaving 'a', 'e'
    assert sl == SortedList(['a', 'e'])


def test_delitem_slice_with_step_positive():
    """Test deleting with positive step > 1."""
    sl = SortedList('abcdef')
    del sl[::2]
    # Removes indices 0, 2, 4 ('a', 'c', 'e'), leaving 'b', 'd', 'f'
    assert sl == SortedList(['b', 'd', 'f'])


def test_delitem_slice_with_step_zero():
    """Test deleting with step=0 (should delete nothing)."""
    sl = SortedList('abcde')
    del sl[1:4:0]
    # step=0 means empty range, nothing deleted
    assert sl == SortedList(['a', 'b', 'c', 'd', 'e'])


def test_delitem_slice_with_negative_step():
    """Test deleting with negative step."""
    sl = SortedList('abcdef')
    del sl[::-1]
    # Removes all elements in reverse order
    assert sl == SortedList([])


def test_delitem_slice_from_start_with_step():
    """Test deleting from start with step (start=0 case)."""
    sl = SortedList('abcdef')
    del sl[::3]
    # Removes indices 0, 3 ('a', 'd'), leaving 'b', 'c', 'e', 'f'
    assert sl == SortedList(['b', 'c', 'e', 'f'])


def test_delitem_slice_to_end_with_step():
    """Test deleting to end with step (stop=len case)."""
    sl = SortedList('abcdef')
    del sl[::2]
    # Removes indices 0, 2, 4 ('a', 'c', 'e'), leaving 'b', 'd', 'f'
    assert sl == SortedList(['b', 'd', 'f'])


def test_delitem_slice_negative_start():
    """Test deleting with negative start index."""
    sl = SortedList('abcde')
    del sl[-1:]
    # Removes 'e', leaving 'a', 'b', 'c', 'd'
    assert sl == SortedList(['a', 'b', 'c', 'd'])


def test_delitem_slice_negative_stop():
    """Test deleting with negative stop index."""
    sl = SortedList('abcde')
    del sl[:2]
    # Removes 'a', 'b', leaving 'c', 'd', 'e'
    assert sl == SortedList(['c', 'd', 'e'])


def test_delitem_slice_empty_result():
    """Test deleting entire list leaving empty."""
    sl = SortedList('abc')
    del sl[:]
    assert sl == SortedList([])


def test_delitem_slice_single_element():
    """Test deleting single element via slice."""
    sl = SortedList('abcde')
    del sl[2:3]
    # Removes 'c' at index 2
    assert sl == SortedList(['a', 'b', 'd', 'e'])


def test_delitem_slice_out_of_bounds():
    """Test deleting with out-of-bounds indices."""
    sl = SortedList('abc')
    del sl[5:10]
    # No elements to delete, list unchanged
    assert sl == SortedList(['a', 'b', 'c'])


def test_delitem_slice_with_step_2():
    """Test deleting with step=2 (boundary check for step==1 condition)."""
    sl = SortedList('abcdefgh')
    del sl[::2]
    # Removes indices 0, 2, 4, 6 ('a', 'c', 'e', 'g'), leaving 'b', 'd', 'f', 'h'
    assert sl == SortedList(['b', 'd', 'f', 'h'])


def test_delitem_slice_with_step_minus_1():
    """Test deleting with step=-1 (boundary check for step>0 condition)."""
    sl = SortedList('abcde')
    del sl[::-1]
    # Removes all elements
    assert sl == SortedList([])


def test_delitem_slice_start_0():
    """Test deleting from start (start==0 case)."""
    sl = SortedList('abcde')
    del sl[:3]
    # Removes 'a', 'b', 'c'
    assert sl == SortedList(['d', 'e'])


def test_delitem_slice_stop_len():
    """Test deleting to end (stop==len case)."""
    sl = SortedList('abcde')
    del sl[2:]
    # Removes 'c', 'd', 'e'
    assert sl == SortedList(['a', 'b'])