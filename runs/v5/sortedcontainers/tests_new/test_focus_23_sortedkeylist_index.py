from operator import neg
import pytest
from sortedcontainers import SortedKeyList


def test_index_negative_start():
    """Test negative start index handling."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    # Negative start should be converted to positive index
    # -2 maps to index 3 (5 - 2 = 3), value 3 is at index 2
    assert skl.index(3, start=-2) == 2


def test_index_start_zero():
    """Test start=0 boundary."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    # 3 is at index 2, start=0 means search from beginning
    assert skl.index(3, start=0) == 2


def test_index_start_one():
    """Test start=1 boundary."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    # 3 is at index 2, start=1 means search from index 1
    assert skl.index(3, start=1) == 2


def test_index_negative_stop():
    """Test negative stop index handling."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    # -2 maps to index 3 (5 - 2 = 3), so range is [0, 3)
    # 3 is at index 2, which is in range [0, 3)
    assert skl.index(3, stop=-2) == 2


def test_index_stop_zero():
    """Test stop=0 boundary."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    # 3 is at index 2, stop=0 means range is empty [0, 0)
    with pytest.raises(ValueError, match="3 is not in list"):
        skl.index(3, stop=0)


def test_index_stop_one():
    """Test stop=1 boundary."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    # 3 is at index 2, stop=1 means range is [0, 1)
    # index 2 is not in [0, 1)
    with pytest.raises(ValueError, match="3 is not in list"):
        skl.index(3, stop=1)


def test_index_value_not_in_list():
    """Test ValueError when value is not in list."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    with pytest.raises(ValueError, match="5 is not in list"):
        skl.index(5)


def test_index_value_outside_range():
    """Test ValueError when value is outside start/stop range."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    # 3 is at index 2, range [3, 4) doesn't include index 2
    with pytest.raises(ValueError, match="3 is not in list"):
        skl.index(3, start=3, stop=4)


def test_index_with_key_function():
    """Test index with key function."""
    # From docstring: SortedKeyList([5, 4, 3, 2, 1], key=neg)
    # With neg key: 5->-5, 4->-4, 3->-3, 2->-2, 1->-1
    # Sorted by neg (ascending): -5, -4, -3, -2, -1
    # So list order is: 5, 4, 3, 2, 1
    # 2 is at index 3
    skl = SortedKeyList([5, 4, 3, 2, 1], key=neg)
    assert skl.index(2) == 3


def test_index_empty_list():
    """Test index on empty list raises ValueError."""
    skl = SortedKeyList()
    with pytest.raises(ValueError, match="1 is not in list"):
        skl.index(1)


def test_index_stop_greater_than_len():
    """Test stop beyond list length."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    # 3 is at index 2, stop=100 means range is [0, 5)
    assert skl.index(3, stop=100) == 2


def test_index_start_greater_than_stop():
    """Test start > stop raises ValueError."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    # start=5, stop=2 means range is invalid
    with pytest.raises(ValueError, match="3 is not in list"):
        skl.index(3, start=5, stop=2)