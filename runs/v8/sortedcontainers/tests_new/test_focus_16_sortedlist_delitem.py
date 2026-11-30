from sortedcontainers import SortedList
import pytest


def test_delitem_single_index():
    """Test deleting a single element by index (non-slice)."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    del sl[2]
    assert list(sl) == ['a', 'b', 'd', 'e']


def test_delitem_slice_from_start():
    """Test slice deletion starting at 0 (start == 0)."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    del sl[:2]
    # Removing first 2 elements leaves ['c', 'd', 'e']
    assert list(sl) == ['c', 'd', 'e']


def test_delitem_slice_to_end():
    """Test slice deletion ending at len (stop == self._len)."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    del sl[2:]
    # Removing from index 2 to end leaves ['a', 'b']
    assert list(sl) == ['a', 'b']


def test_delitem_slice_neither_start_nor_end():
    """Test slice deletion not starting at 0 and not ending at len."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e', 'f', 'g'])
    del sl[2:5]
    # Removing indices 2,3,4 leaves ['a', 'b', 'f', 'g']
    assert list(sl) == ['a', 'b', 'f', 'g']


def test_delitem_slice_with_step_zero():
    """Test slice deletion with step=0 (should not delete anything)."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    del sl[::0]
    # step=0 means no valid indices, list unchanged
    assert list(sl) == ['a', 'b', 'c', 'd', 'e']


def test_delitem_slice_with_step_two():
    """Test slice deletion with step=2."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e', 'f'])
    del sl[::2]
    # Removing indices 0, 2, 4 leaves ['b', 'd', 'f']
    assert list(sl) == ['b', 'd', 'f']


def test_delitem_slice_with_negative_step():
    """Test slice deletion with negative step."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    del sl[::-2]
    # Removing indices from end with step -2: 4, 2 -> removes 'e', 'c'
    # Leaves ['a', 'b', 'd']
    assert list(sl) == ['a', 'b', 'd']


def test_delitem_empty_slice():
    """Test deleting an empty slice (start == stop)."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    del sl[2:2]
    # Empty slice removes nothing
    assert list(sl) == ['a', 'b', 'c', 'd', 'e']


def test_delitem_all_elements():
    """Test deleting all elements (start == 0 and stop == len)."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    del sl[:]
    # All elements removed
    assert list(sl) == []


def test_delitem_out_of_range_index():
    """Test deleting with out of range index raises IndexError."""
    sl = SortedList(['a', 'b', 'c'])
    with pytest.raises(IndexError):
        del sl[10]


def test_delitem_slice_out_of_range():
    """Test deleting with out of range slice indices."""
    sl = SortedList(['a', 'b', 'c'])
    del sl[10:20]
    # Slice handles out of range gracefully
    assert list(sl) == ['a', 'b', 'c']


def test_delitem_slice_start_one():
    """Test slice deletion with start=1 (not 0)."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    del sl[1:3]
    # Removes indices 1,2 ('b', 'c'), leaves ['a', 'd', 'e']
    assert list(sl) == ['a', 'd', 'e']


def test_delitem_slice_stop_one():
    """Test slice deletion with stop=1."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    del sl[:1]
    # Removes index 0 ('a'), leaves ['b', 'c', 'd', 'e']
    assert list(sl) == ['b', 'c', 'd', 'e']


def test_delitem_slice_stop_two():
    """Test slice deletion with stop=2."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    del sl[:2]
    # Removes indices 0,1 ('a', 'b'), leaves ['c', 'd', 'e']
    assert list(sl) == ['c', 'd', 'e']


def test_delitem_slice_with_step_one_not_starting_at_zero():
    """Test slice with step=1 where start != 0 and stop != len."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e', 'f'])
    del sl[1:4]
    # Removes indices 1,2,3 ('b', 'c', 'd'), leaves ['a', 'e', 'f']
    assert list(sl) == ['a', 'e', 'f']


def test_delitem_slice_with_step_one_starting_at_zero_not_to_end():
    """Test slice with step=1 where start=0 but stop != len."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    del sl[:3]
    # Removes indices 0,1,2 ('a', 'b', 'c'), leaves ['d', 'e']
    assert list(sl) == ['d', 'e']


def test_delitem_slice_with_step_one_ending_at_len_not_starting_at_zero():
    """Test slice with step=1 where stop=len but start != 0."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e'])
    del sl[2:]
    # Removes indices 2,3,4 ('c', 'd', 'e'), leaves ['a', 'b']
    assert list(sl) == ['a', 'b']


def test_delitem_single_element_list():
    """Test deleting the only element from a single-element list."""
    sl = SortedList(['a'])
    del sl[0]
    assert list(sl) == []


def test_delitem_slice_with_step_one_optimization():
    """Test that slice with step=1 and start=0 or stop=len is handled."""
    sl = SortedList(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j'])
    # Delete all except first and last
    del sl[1:-1]
    assert list(sl) == ['a', 'j']