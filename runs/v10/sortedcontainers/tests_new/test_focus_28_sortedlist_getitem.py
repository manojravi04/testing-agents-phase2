from sortedcontainers import SortedList
import pytest

def test_getitem_positive_index():
    """Test positive index access."""
    sl = SortedList('abcde')
    assert sl[0] == 'a'
    assert sl[1] == 'b'
    assert sl[2] == 'c'
    assert sl[4] == 'e'

def test_getitem_negative_index_boundary():
    """Test negative index boundary - len_last < index < 0 condition."""
    sl = SortedList('abcde')
    assert sl[-1] == 'e'
    assert sl[-2] == 'd'
    assert sl[-3] == 'c'
    assert sl[-4] == 'b'
    assert sl[-5] == 'a'

def test_getitem_zero_index():
    """Test index == 0 boundary."""
    sl = SortedList('abcde')
    assert sl[0] == 'a'

def test_getitem_empty_list():
    """Test getitem on empty list raises IndexError."""
    sl = SortedList()
    with pytest.raises(IndexError):
        sl[0]
    with pytest.raises(IndexError):
        sl[-1]

def test_getitem_slice_step_one():
    """Test slice with step == 1."""
    sl = SortedList('abcde')
    assert sl[2:5] == ['c', 'd', 'e']
    assert sl[1:4] == ['b', 'c', 'd']

def test_getitem_slice_step_other():
    """Test slice with step != 1, != -1."""
    sl = SortedList('abcde')
    assert sl[::2] == ['a', 'c', 'e']
    assert sl[1::2] == ['b', 'd']
    assert sl[2:5:2] == ['c', 'e']

def test_getitem_duplicate_values():
    """Test getitem with duplicate values in sorted list."""
    sl = SortedList([1, 2, 2, 3, 4])
    assert sl[0] == 1
    assert sl[1] == 2
    assert sl[2] == 2
    assert sl[3] == 3
    assert sl[4] == 4
    assert sl[-1] == 4
    assert sl[-2] == 3
    assert sl[-3] == 2
