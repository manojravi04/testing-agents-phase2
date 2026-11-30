from sortedcontainers import SortedList
import pytest


def test_pop_empty():
    """Test that pop raises IndexError on empty list."""
    sl = SortedList()
    with pytest.raises(IndexError):
        sl.pop()


def test_pop_default_negative_one():
    """Test pop() with default index -1 returns last element."""
    sl = SortedList('abcde')
    assert sl.pop() == 'e'
    assert sl == SortedList('abcd')


def test_pop_index_zero():
    """Test pop(0) removes first element."""
    sl = SortedList('abcde')
    assert sl.pop(0) == 'a'
    assert sl == SortedList('bcde')


def test_pop_index_one():
    """Test pop(1) removes second element (unchecked line 1360)."""
    sl = SortedList('abcde')
    assert sl.pop(1) == 'b'
    assert sl == SortedList('acde')


def test_pop_negative_two():
    """Test pop(-2) removes second-to-last element."""
    sl = SortedList('abcde')
    assert sl.pop(-2) == 'd'
    assert sl == SortedList('abce')


def test_pop_index_one_with_duplicates():
    """Test pop(1) with duplicate values."""
    sl = SortedList([1, 2, 2, 3, 4])
    assert sl.pop(1) == 2
    assert sl == SortedList([1, 2, 3, 4])


def test_pop_with_key_function():
    """Test pop with key function sorts by key value."""
    sl = SortedList([3, 1, 2], key=lambda x: -x)
    assert sl == SortedList([3, 1, 2], key=lambda x: -x)
    assert sl.pop() == 1
    assert sl == SortedList([3, 2], key=lambda x: -x)


def test_pop_index_out_of_range():
    """Test pop with index beyond list length raises IndexError."""
    sl = SortedList('abc')
    with pytest.raises(IndexError):
        sl.pop(100)