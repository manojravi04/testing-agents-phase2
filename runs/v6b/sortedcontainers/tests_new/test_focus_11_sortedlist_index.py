from sortedcontainers import SortedList
import pytest


def test_index_negative_start_minus_one():
    """Test negative start index of -1 (should point to last element)."""
    sl = SortedList('abcde')
    # 'e' is at index 4, start=-1 should mean start from index 4
    assert sl.index('e', start=-1) == 4


def test_index_negative_start_minus_two():
    """Test negative start index of -2."""
    sl = SortedList('abcde')
    # 'd' is at index 3, start=-2 should mean start from index 3 (5-2=3)
    assert sl.index('d', start=-2) == 3


def test_index_negative_start_zero():
    """Test start index of 0."""
    sl = SortedList('abcde')
    assert sl.index('a', start=0) == 0
    assert sl.index('d', start=0) == 3


def test_index_negative_start_one():
    """Test start index of 1."""
    sl = SortedList('abcde')
    # 'd' is at index 3, should be found when starting from index 1
    assert sl.index('d', start=1) == 3


def test_index_negative_start_too_negative():
    """Test negative start that becomes negative after conversion."""
    sl = SortedList('abcde')
    # start=-10: -10 - 5 = -15, then clamped to 0
    # 'd' should still be found at index 3
    assert sl.index('d', start=-10) == 3


def test_index_negative_stop_minus_one():
    """Test negative stop index of -1."""
    sl = SortedList('abcde')
    # stop=-1 means stop at index 4 (5-1=4), exclusive
    # 'd' is at index 3, should be found
    assert sl.index('d', stop=-1) == 3


def test_index_negative_stop_minus_two():
    """Test negative stop index of -2."""
    sl = SortedList('abcde')
    # stop=-2 means stop at index 3 (5-2=3), exclusive
    # 'd' is at index 3, should NOT be found in [0, 3)
    with pytest.raises(ValueError):
        sl.index('d', stop=-2)


def test_index_empty_list():
    """Test index on empty list raises ValueError."""
    sl = SortedList()
    with pytest.raises(ValueError, match='is not in list'):
        sl.index('a')


def test_index_value_not_in_start_stop_range():
    """Test value exists but not in start/stop range."""
    sl = SortedList('abcde')
    # 'd' is at index 3, but start=4, stop=5 means search in [4, 5)
    with pytest.raises(ValueError, match='is not in list'):
        sl.index('d', start=4, stop=5)


def test_index_value_not_in_range_start_stop():
    """Test value not in range when start > stop."""
    sl = SortedList('abcde')
    # start=4, stop=3 means empty range
    with pytest.raises(ValueError, match='is not in list'):
        sl.index('d', start=4, stop=3)


def test_index_negative_start_stop():
    """Test both start and stop as negative indices."""
    sl = SortedList('abcde')
    # start=-2 means start from index 3, stop=-1 means stop at index 4
    # 'd' is at index 3, should be found in [3, 4)
    assert sl.index('d', start=-2, stop=-1) == 3


def test_index_negative_start_stop_value_not_in_range():
    """Test value not in negative start/stop range."""
    sl = SortedList('abcde')
    # start=-2 (index 3), stop=-1 (index 4)
    # 'e' is at index 4, not in [3, 4)
    with pytest.raises(ValueError, match='is not in list'):
        sl.index('e', start=-2, stop=-1)


def test_index_duplicate_values_first():
    """Test index returns first occurrence of duplicate value."""
    sl = SortedList([1, 2, 2, 3])
    # First '2' is at index 1
    assert sl.index(2) == 1


def test_index_duplicate_values_with_start():
    """Test index with start parameter on duplicates."""
    sl = SortedList([1, 2, 2, 3])
    # start=2 means start from index 2
    # '2' at index 2 should be found
    assert sl.index(2, start=2) == 2


def test_index_negative_start_clamped_to_zero():
    """Test negative start is clamped to 0."""
    sl = SortedList(range(10))
    # start=-100 should be clamped to 0
    # value at index 5 should be found
    assert sl.index(5, start=-100) == 5


def test_index_negative_stop_clamped_to_zero():
    """Test negative stop is clamped to 0."""
    sl = SortedList(range(10))
    # stop=-100 should be clamped to 0
    # value at index 5 should NOT be found (range [0, 0) is empty)
    with pytest.raises(ValueError, match='is not in list'):
        sl.index(5, stop=-100)


def test_index_negative_start_stop_clamped():
    """Test both start and stop clamped properly."""
    sl = SortedList(range(10))
    # start=-100 -> 0, stop=-50 -> 0
    # range [0, 0) is empty, value at index 5 should NOT be found
    with pytest.raises(ValueError, match='is not in list'):
        sl.index(5, start=-100, stop=-50)