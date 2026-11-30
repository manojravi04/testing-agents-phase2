from sortedcontainers import SortedList
import pytest


def test_index_basic():
    """Basic index lookup with positive value."""
    sl = SortedList('abcde')
    assert sl.index('d') == 3


def test_index_not_found():
    """Value not present raises ValueError."""
    sl = SortedList('abcde')
    with pytest.raises(ValueError, match="'z' is not in list"):
        sl.index('z')


def test_index_empty_list():
    """Empty list raises ValueError for any value."""
    sl = SortedList()
    with pytest.raises(ValueError, match="'' is not in list"):
        sl.index('x')


def test_index_negative_start():
    """Negative start index is handled correctly."""
    sl = SortedList('abcde')
    # start=-1 should work and be treated as start from end
    # For list ['a','b','c','d','e'], start=-1 means index 4
    # 'e' is at index 4, which should be found
    assert sl.index('e', start=-1) == 4


def test_index_negative_start_not_found():
    """Negative start with value outside range."""
    sl = SortedList('abcde')
    # start=-1 means we look from index 4 onwards
    # 'a' is at index 0, which is before our start
    with pytest.raises(ValueError, match="'a' is not in list"):
        sl.index('a', start=-1)


def test_index_negative_stop():
    """Negative stop index is handled correctly."""
    sl = SortedList('abcde')
    # stop=-1 means we look up to index 4 (exclusive)
    # 'd' is at index 3, which should be found
    assert sl.index('d', stop=-1) == 3


def test_index_negative_start_stop():
    """Both negative start and stop work together."""
    sl = SortedList('abcde')
    # start=-2 means index 3, stop=-1 means index 4
    # 'd' is at index 3, within range
    assert sl.index('d', start=-2, stop=-1) == 3


def test_index_start_stop_boundary():
    """Test start and stop at boundary values."""
    sl = SortedList('abcde')
    # start=0, stop=0 means empty range
    with pytest.raises(ValueError, match="'a' is not in list"):
        sl.index('a', start=0, stop=0)
    
    # start=0, stop=1 means only index 0
    assert sl.index('a', start=0, stop=1) == 0


def test_index_start_stop_zero():
    """Test with start=0 and stop=0."""
    sl = SortedList('abcde')
    # When start=stop, the value cannot be found in range
    with pytest.raises(ValueError, match="'c' is not in list"):
        sl.index('c', start=0, stop=0)


def test_index_multiple_occurrences():
    """Index returns first occurrence within range."""
    sl = SortedList([1, 1, 1, 1, 1])
    # All 1s are at indices 0, 1, 2, 3, 4
    # index should return 0 (first occurrence)
    assert sl.index(1) == 0
    
    # With start=2, should find 1 at index 2
    assert sl.index(1, start=2) == 2


def test_index_negative_start_clamped():
    """Negative start that is too negative is clamped to 0."""
    sl = SortedList('abcde')
    # start=-100 should be treated as start=0
    assert sl.index('a', start=-100) == 0