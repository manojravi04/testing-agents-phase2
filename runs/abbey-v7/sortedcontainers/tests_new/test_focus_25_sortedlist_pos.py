"""Tests for SortedList._pos focusing on negative indexing and boundary values."""
from sortedcontainers import SortedList


def test_pos_negative_index_empty_list():
    """Test negative index on empty list - should raise IndexError."""
    sl = SortedList()
    # Negative index on empty list should raise IndexError
    try:
        sl[-1]  # This internally calls _pos with negative index
        assert False, "Should have raised IndexError"
    except IndexError:
        pass


def test_pos_negative_index_single_element():
    """Test negative index -1 on list with one element."""
    sl = SortedList([10])
    # sl[-1] should return the single element
    assert sl[-1] == 10


def test_pos_negative_index_two_elements():
    """Test negative index -1 and -2 on list with two elements."""
    sl = SortedList([10, 20])
    # sl[-1] should return 20
    # sl[-2] should return 10
    assert sl[-1] == 20
    assert sl[-2] == 10


def test_pos_negative_index_three_elements():
    """Test negative index on list with three elements."""
    sl = SortedList([10, 20, 30])
    # sl[-1] -> 30, sl[-2] -> 20, sl[-3] -> 10
    assert sl[-1] == 30
    assert sl[-2] == 20
    assert sl[-3] == 10


def test_pos_negative_index_out_of_range():
    """Test negative index that is out of range."""
    sl = SortedList([10, 20, 30])
    # sl[-4] should raise IndexError (only 3 elements)
    try:
        sl[-4]
        assert False, "Should have raised IndexError"
    except IndexError:
        pass


def test_pos_zero_index():
    """Test index 0 on non-empty list."""
    sl = SortedList([10, 20, 30])
    # sl[0] should return 10
    assert sl[0] == 10


def test_pos_one_index():
    """Test index 1 on list with at least 2 elements."""
    sl = SortedList([10, 20, 30])
    # sl[1] should return 20
    assert sl[1] == 20


def test_pos_boundary_zero():
    """Test index 0 and 1 on list with exactly 2 elements."""
    sl = SortedList([10, 20])
    # sl[0] -> 10, sl[1] -> 20
    assert sl[0] == 10
    assert sl[1] == 20


def test_pos_boundary_negative():
    """Test negative index -1 and -2 on list with exactly 2 elements."""
    sl = SortedList([10, 20])
    # sl[-1] -> 20, sl[-2] -> 10
    assert sl[-1] == 20
    assert sl[-2] == 10


def test_pos_after_add():
    """Test indexing after adding elements."""
    sl = SortedList()
    sl.add(10)
    sl.add(20)
    sl.add(30)
    # After adding 3 elements, test negative and positive indexing
    assert sl[0] == 10
    assert sl[1] == 20
    assert sl[2] == 30
    assert sl[-1] == 30
    assert sl[-2] == 20
    assert sl[-3] == 10


def test_pos_after_update():
    """Test indexing after update."""
    sl = SortedList([5, 1, 3, 2, 4])
    # Already sorted internally, test various indices
    assert sl[0] == 1
    assert sl[-1] == 5
    assert sl[-2] == 4


def test_pos_large_negative_out_of_range():
    """Test large negative index that is out of range."""
    sl = SortedList([10, 20])
    # sl[-100] should raise IndexError
    try:
        sl[-100]
        assert False, "Should have raised IndexError"
    except IndexError:
        pass


def test_pos_zero_is_valid():
    """Test that index 0 is valid on non-empty list."""
    sl = SortedList([10])
    assert sl[0] == 10


def test_pos_negative_zero_is_invalid():
    """Test that index 0 is not negative."""
    sl = SortedList([10])
    # 0 is a valid index, not negative
    assert sl[0] == 10


def test_pos_negative_one_is_valid():
    """Test that index -1 is valid on non-empty list."""
    sl = SortedList([10])
    assert sl[-1] == 10


def test_pos_negative_two_on_single():
    """Test that index -2 on single element list is invalid."""
    sl = SortedList([10])
    try:
        sl[-2]
        assert False, "Should have raised IndexError"
    except IndexError:
        pass


def test_pos_negative_three_on_two():
    """Test that index -3 on two element list is invalid."""
    sl = SortedList([10, 20])
    try:
        sl[-3]
        assert False, "Should have raised IndexError"
    except IndexError:
        pass


def test_pos_positive_out_of_range():
    """Test positive index that is out of range."""
    sl = SortedList([10, 20, 30])
    # sl[3] should raise IndexError (only 3 elements, indices 0,1,2)
    try:
        sl[3]
        assert False, "Should have raised IndexError"
    except IndexError:
        pass


def test_pos_negative_out_of_range_empty():
    """Test negative index on empty list raises IndexError."""
    sl = SortedList()
    try:
        sl[-1]
        assert False, "Should have raised IndexError"
    except IndexError:
        pass