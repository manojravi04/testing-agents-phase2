import pytest
from sortedcontainers import SortedList


def test_contains_empty_list():
    """Test that an empty sorted list does not contain any value."""
    sl = SortedList()
    assert 1 not in sl
    assert "" not in sl
    assert "a" not in sl


def test_contains_single_element():
    """Test containment with a single element in the list."""
    sl = SortedList([5])
    assert 5 in sl
    assert 4 not in sl
    assert 6 not in sl


def test_contains_multiple_elements():
    """Test containment with multiple elements in the list."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert 1 in sl
    assert 3 in sl
    assert 5 in sl
    assert 0 not in sl
    assert 6 not in sl


def test_contains_duplicates():
    """Test containment with duplicate values in the list."""
    sl = SortedList([1, 1, 1, 2, 2])
    assert 1 in sl
    assert 2 in sl
    assert 3 not in sl


def test_contains_strings():
    """Test containment with string values."""
    sl = SortedList(['a', 'b', 'c'])
    assert 'a' in sl
    assert 'b' in sl
    assert 'c' in sl
    assert 'd' not in sl
    assert '' not in sl


def test_contains_after_add():
    """Test containment after adding elements via add method."""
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
    """Test containment after update operation."""
    sl = SortedList()
    sl.update([1, 2, 3, 4, 5])
    assert 1 in sl
    assert 3 in sl
    assert 5 in sl
    assert 0 not in sl
    assert 6 not in sl


def test_contains_boundary_values():
    """Test containment at boundary values (just below, at, and just above)."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert 0 not in sl  # Just below minimum
    assert 1 in sl      # Minimum
    assert 5 in sl      # Maximum
    assert 6 not in sl  # Just above maximum