"""Tests for SortedList.__contains__ focusing on unchecked lines."""
from sortedcontainers import SortedList


def test_contains_empty_list():
    """Test __contains__ with empty list - should return False."""
    sl = SortedList()
    assert 1 not in sl
    assert "a" not in sl
    assert sl.__contains__(1) is False


def test_contains_value_present():
    """Test __contains__ with value present in list."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert 3 in sl
    assert sl.__contains__(3) is True


def test_contains_value_not_present():
    """Test __contains__ with value not present in list."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert 0 not in sl
    assert 6 not in sl
    assert 2.5 not in sl
    assert sl.__contains__(0) is False
    assert sl.__contains__(6) is False


def test_contains_after_add():
    """Test __contains__ after adding values."""
    sl = SortedList()
    sl.add(1)
    sl.add(2)
    sl.add(3)
    assert 1 in sl
    assert 2 in sl
    assert 3 in sl
    assert 0 not in sl
    assert 4 not in sl


def test_contains_after_update():
    """Test __contains__ after updating with multiple values."""
    sl = SortedList()
    sl.update([5, 3, 1, 4, 2])
    assert 1 in sl
    assert 2 in sl
    assert 3 in sl
    assert 4 in sl
    assert 5 in sl
    assert 0 not in sl
    assert 6 not in sl


def test_contains_zero():
    """Test __contains__ with value 0."""
    sl = SortedList([0, 1, 2, 3])
    assert 0 in sl
    assert sl.__contains__(0) is True


def test_contains_negative():
    """Test __contains__ with negative values."""
    sl = SortedList([-3, -1, 0, 1, 3])
    assert -3 in sl
    assert -1 in sl
    assert 0 in sl
    assert 1 in sl
    assert 3 in sl
    assert -2 not in sl
    assert 2 not in sl


def test_contains_float():
    """Test __contains__ with float values."""
    sl = SortedList([0.5, 1.5, 2.5, 3.5])
    assert 1.5 in sl
    assert 0.5 in sl
    assert 2.5 in sl
    assert 3.5 in sl
    assert 1.0 not in sl
    assert 2.0 not in sl


def test_contains_string():
    """Test __contains__ with string values."""
    sl = SortedList(["apple", "banana", "cherry"])
    assert "apple" in sl
    assert "banana" in sl
    assert "cherry" in sl
    assert "apricot" not in sl
    assert "grape" not in sl


def test_contains_single_element():
    """Test __contains__ with single element list."""
    sl = SortedList([42])
    assert 42 in sl
    assert sl.__contains__(42) is True
    assert 41 not in sl
    assert 43 not in sl


def test_contains_duplicate_values():
    """Test __contains__ with duplicate values in list."""
    sl = SortedList([1, 1, 2, 2, 3])
    assert 1 in sl
    assert 2 in sl
    assert 3 in sl
    assert 0 not in sl
    assert 4 not in sl


def test_contains_after_remove():
    """Test __contains__ after removing values."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.remove(3)
    assert 3 not in sl
    assert 1 in sl
    assert 2 in sl
    assert 4 in sl
    assert 5 in sl


def test_contains_after_clear():
    """Test __contains__ after clearing list."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.clear()
    assert 1 not in sl
    assert 2 not in sl
    assert 3 not in sl
    assert 4 not in sl
    assert 5 not in sl
    assert sl.__contains__(1) is False


def test_contains_with_key_function():
    """Test __contains__ with key function."""
    def key_func(x):
        return x % 3
    
    sl = SortedList([1, 2, 3, 4, 5], key=key_func)
    # With key function, values are sorted by key
    # 1->1, 2->2, 3->0, 4->1, 5->2
    # Sorted order: 3, 1, 4, 2, 5
    assert 3 in sl
    assert 1 in sl
    assert 4 in sl
    assert 2 in sl
    assert 5 in sl
    assert 0 not in sl
    assert 6 not in sl


def test_contains_boundary_values():
    """Test __contains__ at boundary values."""
    sl = SortedList([1, 2, 3, 4, 5])
    # Just below minimum
    assert 0 not in sl
    # At minimum
    assert 1 in sl
    # At maximum
    assert 5 in sl
    # Just above maximum
    assert 6 not in sl
    # In middle
    assert 3 in sl