from sortedcontainers import SortedList


def test_contains_empty_list():
    """Test that contains returns False for empty list."""
    sl = SortedList()
    assert 1 not in sl
    assert "a" not in sl


def test_contains_single_element():
    """Test that contains works with single element list."""
    sl = SortedList([1])
    assert 1 in sl
    assert 2 not in sl
    assert 0 not in sl


def test_contains_value_at_beginning():
    """Test that contains works when value is at the beginning."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert 1 in sl
    assert 0 not in sl


def test_contains_value_at_end():
    """Test that contains works when value is at the end."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert 5 in sl
    assert 6 not in sl


def test_contains_value_in_middle():
    """Test that contains works when value is in the middle."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert 3 in sl
    assert 2 not in sl


def test_contains_duplicate_values():
    """Test that contains works with duplicate values."""
    sl = SortedList([1, 1, 1, 2, 2, 3])
    assert 1 in sl
    assert 2 in sl
    assert 3 in sl
    assert 0 not in sl


def test_contains_string_values():
    """Test that contains works with string values."""
    sl = SortedList(['a', 'b', 'c'])
    assert 'a' in sl
    assert 'b' in sl
    assert 'c' in sl
    assert 'd' not in sl
    assert 'A' not in sl  # case-sensitive


def test_contains_after_add():
    """Test that contains works after adding elements."""
    sl = SortedList()
    sl.add(1)
    assert 1 in sl
    sl.add(2)
    assert 2 in sl
    assert 1 in sl
    sl.add(3)
    assert 3 in sl


def test_contains_after_update():
    """Test that contains works after updating with multiple values."""
    sl = SortedList()
    sl.update([1, 2, 3, 4, 5])
    assert 1 in sl
    assert 5 in sl
    assert 3 in sl
    assert 0 not in sl
    assert 6 not in sl


def test_contains_with_duplicates_after_update():
    """Test that contains works with duplicate values after update."""
    sl = SortedList()
    sl.update([1, 1, 2, 2, 2, 3])
    assert 1 in sl
    assert 2 in sl
    assert 3 in sl


def test_contains_negative_numbers():
    """Test that contains works with negative numbers."""
    sl = SortedList([-5, -3, -1, 0, 1, 3, 5])
    assert -5 in sl
    assert -3 in sl
    assert 0 in sl
    assert 1 in sl
    assert -6 not in sl
    assert 6 not in sl


def test_contains_float_values():
    """Test that contains works with float values."""
    sl = SortedList([1.0, 2.0, 3.0])
    assert 1.0 in sl
    assert 2.0 in sl
    assert 3.0 in sl
    assert 1.5 not in sl
    assert 4.0 not in sl