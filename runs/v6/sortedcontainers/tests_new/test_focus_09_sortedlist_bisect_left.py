from sortedcontainers import SortedList

def test_empty_list_returns_zero():
    """Test bisect_left on empty list - should return 0 for insertion at beginning."""
    sl = SortedList()
    assert sl.bisect_left(100) == 0

def test_single_element_returns_zero_for_smaller():
    """Test bisect_left with single element - smaller value returns 0."""
    sl = SortedList([10])
    assert sl.bisect_left(5) == 0

def test_single_element_returns_one_for_larger():
    """Test bisect_left with single element - larger value returns 1."""
    sl = SortedList([10])
    assert sl.bisect_left(15) == 1

def test_single_element_returns_zero_for_equal():
    """Test bisect_left with single element - equal value returns 0 (left of existing)."""
    sl = SortedList([10])
    assert sl.bisect_left(10) == 0

def test_two_elements_insert_between():
    """Test bisect_left with two elements - insert between existing values."""
    sl = SortedList([10, 20])
    assert sl.bisect_left(15) == 1

def test_multiple_existing_values():
    """Test bisect_left with multiple existing values - before first match."""
    sl = SortedList([10, 11, 12, 13, 14])
    assert sl.bisect_left(12) == 2

def test_insert_at_end():
    """Test bisect_left - value larger than all existing."""
    sl = SortedList([1, 2, 3])
    assert sl.bisect_left(10) == 3

def test_insert_at_start():
    """Test bisect_left - value smaller than all existing."""
    sl = SortedList([1, 2, 3])
    assert sl.bisect_left(0) == 0

def test_with_negative_values():
    """Test bisect_left with negative values."""
    sl = SortedList([-5, -1, 0, 5])
    assert sl.bisect_left(-2) == 1

def test_with_float_values():
    """Test bisect_left with float values."""
    sl = SortedList([1.0, 2.0, 3.0])
    assert sl.bisect_left(2.5) == 2

def test_with_strings():
    """Test bisect_left with string values."""
    sl = SortedList(['a', 'c', 'e'])
    assert sl.bisect_left('b') == 1

def test_with_existing_string():
    """Test bisect_left with string that exists in list."""
    sl = SortedList(['a', 'c', 'e'])
    assert sl.bisect_left('c') == 1
