from sortedcontainers import SortedList
import pytest

def test_empty_list_indexing():
    """Test indexing on empty list raises IndexError."""
    sl = SortedList()
    with pytest.raises(IndexError, match='list index out of range'):
        sl[0]
    with pytest.raises(IndexError, match='list index out of range'):
        sl[-1]
    with pytest.raises(IndexError, match='list index out of range'):
        sl[10]

def test_single_element_list():
    """Test indexing on single element list."""
    sl = SortedList([42])
    assert sl[0] == 42
    assert sl[-1] == 42
    with pytest.raises(IndexError):
        sl[1]
    with pytest.raises(IndexError):
        sl[-2]

def test_slice_with_step_one():
    """Test slice with step=1 covering multiple internal lists."""
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    assert sl[0:5] == [1, 2, 3, 4, 5]
    assert sl[3:8] == [4, 5, 6, 7, 8]
    assert sl[5:] == [6, 7, 8, 9, 10]
    assert sl[:3] == [1, 2, 3]

def test_slice_with_step_two():
    """Test slice with step=2."""
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    assert sl[::2] == [1, 3, 5, 7, 9]
    assert sl[1::2] == [2, 4, 6, 8, 10]
    assert sl[3:8:2] == [4, 6, 8]

def test_slice_with_step_zero():
    """Test slice with step=0 raises ValueError."""
    sl = SortedList([1, 2, 3, 4, 5])
    with pytest.raises(ValueError):
        sl[::0]

def test_index_boundary_positive():
    """Test positive index boundaries: 0, 1, and len."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl[0] == 1
    assert sl[1] == 2
    with pytest.raises(IndexError):
        sl[5]
    with pytest.raises(IndexError):
        sl[6]

def test_slice_full_list():
    """Test slice covering entire list."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl[:] == [1, 2, 3, 4, 5]
    assert sl[0:5] == [1, 2, 3, 4, 5]

def test_slice_empty_result():
    """Test slice that returns empty list."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl[5:5] == []
    assert sl[3:3] == []
    assert sl[10:20] == []
    assert sl[5:10] == []

def test_slice_single_element():
    """Test slice returning single element."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl[2:3] == [3]
    assert sl[4:5] == [5]

def test_slice_with_step_one_reverse():
    """Test slice with step=1 where start > stop."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl[5:0] == []
    assert sl[10:5] == []

def test_index_out_of_range_positive():
    """Test positive index out of range."""
    sl = SortedList([1, 2, 3])
    with pytest.raises(IndexError):
        sl[100]
    with pytest.raises(IndexError):
        sl[3]
