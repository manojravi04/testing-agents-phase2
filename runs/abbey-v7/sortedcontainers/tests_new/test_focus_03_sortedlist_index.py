from sortedcontainers import SortedList
import pytest

def test_index_start_negative_two():
    """Test boundary: start=-2 should work correctly."""
    sl = SortedList([1, 2, 3])
    assert sl.index(2, start=-2) == 1

def test_index_start_negative_one():
    """Test boundary: start=-1 should work correctly."""
    sl = SortedList([1, 2, 3])
    assert sl.index(2, start=-1) == 1

def test_index_start_zero_value_at_zero():
    """Test: value at index 0 with start=0."""
    sl = SortedList([1, 2, 3])
    assert sl.index(1, start=0) == 0

def test_index_start_one_value_at_zero():
    """Test: value at index 0 with start=1 should raise ValueError."""
    sl = SortedList([1, 2, 3])
    with pytest.raises(ValueError, match='is not in list'):
        sl.index(1, start=1)

def test_index_start_one_value_at_one():
    """Test: value at index 1 with start=1."""
    sl = SortedList([1, 2, 3])
    assert sl.index(2, start=1) == 1

def test_index_start_one_value_at_two():
    """Test: value at index 2 with start=1."""
    sl = SortedList([1, 2, 3])
    assert sl.index(3, start=1) == 2

def test_index_stop_none_default():
    """Test: stop=None should use default end of list."""
    sl = SortedList([1, 2, 3])
    assert sl.index(2) == 1

def test_index_stop_zero():
    """Test: stop=0 should exclude all elements."""
    sl = SortedList([1, 2, 3])
    with pytest.raises(ValueError, match='is not in list'):
        sl.index(1, stop=0)

def test_index_stop_one():
    """Test: stop=1 should include only first element."""
    sl = SortedList([1, 2, 3])
    assert sl.index(1, stop=1) == 0

def test_index_stop_two():
    """Test: stop=2 should include first two elements."""
    sl = SortedList([1, 2, 3])
    assert sl.index(2, stop=2) == 1

def test_index_stop_three():
    """Test: stop=3 should include all elements."""
    sl = SortedList([1, 2, 3])
    assert sl.index(3, stop=3) == 2

def test_index_stop_negative_one():
    """Test: stop=-1 should exclude last element."""
    sl = SortedList([1, 2, 3])
    assert sl.index(2, stop=-1) == 1

def test_index_stop_negative_two():
    """Test: stop=-2 should exclude last two elements."""
    sl = SortedList([1, 2, 3])
    assert sl.index(1, stop=-2) == 0

def test_index_stop_zero_value_at_zero():
    """Test: value at index 0 with stop=0 should raise ValueError."""
    sl = SortedList([1, 2, 3])
    with pytest.raises(ValueError, match='is not in list'):
        sl.index(1, stop=0)

def test_index_value_not_in_list():
    """Test: value not in list should raise ValueError."""
    sl = SortedList([1, 2, 3])
    with pytest.raises(ValueError, match='is not in list'):
        sl.index(4)

def test_index_duplicate_values():
    """Test: first occurrence should be returned for duplicates."""
    sl = SortedList([1, 1, 2, 2, 3])
    assert sl.index(1) == 0
    assert sl.index(2) == 2
    assert sl.index(3) == 4

def test_index_stop_stop_le_start():
    """Test: stop <= start should raise ValueError."""
    sl = SortedList([1, 2, 3])
    with pytest.raises(ValueError, match='is not in list'):
        sl.index(2, start=1, stop=1)
