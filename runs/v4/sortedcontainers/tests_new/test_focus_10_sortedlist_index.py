from sortedcontainers import SortedList
import pytest


def test_index_basic():
    """Test basic index lookup for existing value."""
    sl = SortedList('abcde')
    assert sl.index('d') == 3
    assert sl.index('a') == 0
    assert sl.index('e') == 4


def test_index_not_found():
    """Test ValueError when value not in list."""
    sl = SortedList('abcde')
    with pytest.raises(ValueError) as exc_info:
        sl.index('z')
    assert 'z' in str(exc_info.value)


def test_index_empty_list():
    """Test ValueError on empty list."""
    sl = SortedList()
    with pytest.raises(ValueError) as exc_info:
        sl.index('a')
    assert 'a' in str(exc_info.value)


def test_index_negative_start():
    """Test negative start index."""
    sl = SortedList('abcde')
    # start=-1 means start from position -1 (which is 4 in a 5-element list)
    # 'd' is at position 3, which is before start=4, so should raise
    with pytest.raises(ValueError):
        sl.index('d', start=-1)
    # 'e' is at position 4, which is >= start=4
    assert sl.index('e', start=-1) == 4


def test_index_negative_stop():
    """Test negative stop index."""
    sl = SortedList('abcde')
    # stop=-1 means stop before position -1 (which is 4)
    # 'd' is at 3, which is < 4, so should be found
    assert sl.index('d', stop=-1) == 3
    # 'e' is at 4, but stop is 4 (exclusive), so should raise
    with pytest.raises(ValueError):
        sl.index('e', stop=-1)


def test_index_negative_both():
    """Test negative start and stop indices."""
    sl = SortedList('abcde')
    # start=-2 means start from 3, stop=-1 means stop before 4
    # 'd' is at 3, which is in [3, 4), so should be found
    assert sl.index('d', start=-2, stop=-1) == 3


def test_index_duplicate_values():
    """Test index with duplicate values in list."""
    sl = SortedList([1, 2, 2, 3])
    # First occurrence of 2 is at index 1
    assert sl.index(2) == 1
    # With start=2, skip first 2, find second 2 at index 2
    assert sl.index(2, start=2) == 2
    # With stop=2, only look at index 0-1, 2 is at index 1
    assert sl.index(2, stop=2) == 1


def test_index_start_stop_boundary():
    """Test start and stop at exact boundaries."""
    sl = SortedList('abcde')
    # start=0, stop=5 (default), should find 'd' at 3
    assert sl.index('d', start=0, stop=5) == 3
    # start=3, stop=4, 'd' is at 3, should be found
    assert sl.index('d', start=3, stop=4) == 3
    # start=4, stop=5, 'd' is at 3, not in range, should raise
    with pytest.raises(ValueError):
        sl.index('d', start=4, stop=5)