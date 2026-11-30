from sortedcontainers import SortedList
import pytest

def test_getitem_index_one():
    """Test index == 1 boundary."""
    sl = SortedList('abcde')
    assert sl[1] == 'b'

def test_getitem_index_minus_one():
    """Test index == -1 boundary."""
    sl = SortedList('abcde')
    assert sl[-1] == 'e'

def test_getitem_index_minus_two():
    """Test index == -2 boundary."""
    sl = SortedList('abcde')
    assert sl[-2] == 'd'

def test_getitem_large_negative_index():
    """Test negative index at boundary -len_last."""
    sl = SortedList('abcde')
    assert sl[-5] == 'a'

def test_getitem_small_list():
    """Test getitem on small list."""
    sl = SortedList('ab')
    assert sl[0] == 'a'
    assert sl[1] == 'b'
    assert sl[-1] == 'b'
    assert sl[-2] == 'a'

def test_getitem_single_element():
    """Test getitem on single element list."""
    sl = SortedList('x')
    assert sl[0] == 'x'
    assert sl[-1] == 'x'
    with pytest.raises(IndexError):
        sl[1]
    with pytest.raises(IndexError):
        sl[-2]

def test_getitem_after_add():
    """Test getitem after adding elements."""
    sl = SortedList()
    sl.add(5)
    sl.add(2)
    sl.add(8)
    assert sl[0] == 2
    assert sl[1] == 5
    assert sl[2] == 8
    assert sl[-1] == 8
    assert sl[-2] == 5

def test_getitem_after_update():
    """Test getitem after update with multiple values."""
    sl = SortedList([1, 3, 5])
    sl.update([2, 4, 6])
    assert sl[0] == 1
    assert sl[3] == 4
    assert sl[-1] == 6
    assert sl[-2] == 5

def test_getitem_slice_empty_result():
    """Test slice that results in empty list."""
    sl = SortedList('abcde')
    assert sl[5:5] == []
    assert sl[5:10] == []
    assert sl[10:15] == []

def test_getitem_slice_out_of_bounds():
    """Test slice with start/stop beyond list length."""
    sl = SortedList('abcde')
    assert sl[10:20] == []
    assert sl[0:20] == ['a', 'b', 'c', 'd', 'e']
    assert sl[-10:-5] == []

def test_getitem_slice_with_duplicates():
    """Test slice with duplicate values."""
    sl = SortedList([1, 1, 2, 2, 3, 3])
    assert sl[0:3] == [1, 1, 2]
    assert sl[1:5] == [1, 2, 2, 3]
    assert sl[2:6] == [2, 2, 3, 3]
    assert sl[-1:-5:-1] == [3, 3, 2, 2]

def test_getitem_slice_step_zero():
    """Test slice with step == 0 (should raise ValueError)."""
    sl = SortedList('abcde')
    with pytest.raises(ValueError):
        sl[::0]

def test_getitem_slice_step_positive():
    """Test slice with positive step other than 1."""
    sl = SortedList('abcdef')
    assert sl[::2] == ['a', 'c', 'e']
    assert sl[::3] == ['a', 'd']
    assert sl[::10] == ['a']

def test_getitem_slice_start_zero():
    """Test slice with start == 0."""
    sl = SortedList('abcde')
    assert sl[0:3] == ['a', 'b', 'c']
    assert sl[0:1] == ['a']
    assert sl[0:0] == []

def test_getitem_slice_stop_zero():
    """Test slice with stop == 0."""
    sl = SortedList('abcde')
    assert sl[-2:0] == []
    assert sl[0:0] == []

def test_getitem_slice_start_negative():
    """Test slice with negative start."""
    sl = SortedList('abcde')
    assert sl[-2:5] == ['d', 'e']
    assert sl[-2:-1] == ['d']
    assert sl[-2:-3] == []

def test_getitem_slice_stop_negative():
    """Test slice with negative stop."""
    sl = SortedList('abcde')
    assert sl[0:-1] == ['a', 'b', 'c', 'd']
    assert sl[0:-2] == ['a', 'b', 'c']

def test_getitem_slice_negative_step_out_of_order():
    """Test slice with negative step where start < stop."""
    sl = SortedList('abcde')
    assert sl[1:5:-1] == []
    assert sl[2:4:-1] == []
