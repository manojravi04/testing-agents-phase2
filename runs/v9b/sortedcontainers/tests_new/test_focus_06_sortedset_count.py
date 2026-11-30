from sortedcontainers import SortedSet
import pytest

def test_count_present_value():
    """Test count returns 1 when value is in the sorted set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    assert ss.count(3) == 1, 'count should return 1 for present value'

def test_count_absent_value():
    """Test count returns 0 when value is not in the sorted set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    assert ss.count(10) == 0, 'count should return 0 for absent value'

def test_count_empty_set():
    """Test count returns 0 for empty sorted set."""
    ss = SortedSet()
    assert ss.count(1) == 0, 'count should return 0 for empty set'
    assert ss.count(5) == 0, 'count should return 0 for any value in empty set'

def test_count_single_element():
    """Test count with a single element set."""
    ss = SortedSet([42])
    assert ss.count(42) == 1, 'count should return 1 for the single element'
    assert ss.count(100) == 0, 'count should return 0 for non-existent value'

def test_count_after_add():
    """Test that count works correctly after adding values."""
    ss = SortedSet()
    ss.add(5)
    ss.add(10)
    ss.add(15)
    assert ss.count(5) == 1, 'count should return 1 after adding'
    assert ss.count(10) == 1, 'count should return 1 after adding'
    assert ss.count(20) == 0, 'count should return 0 for value never added'

def test_count_after_discard():
    """Test that count returns 0 after discarding a value."""
    ss = SortedSet([1, 2, 3, 4, 5])
    ss.discard(3)
    assert ss.count(3) == 0, 'count should return 0 after discarding value'
    assert ss.count(1) == 1, 'count should still return 1 for other values'

def test_count_with_strings():
    """Test count with string values."""
    ss = SortedSet(['apple', 'banana', 'cherry'])
    assert ss.count('banana') == 1, 'count should work with strings'
    assert ss.count('date') == 0, 'count should return 0 for absent string'

def test_count_with_floats():
    """Test count with float values."""
    ss = SortedSet([1.5, 2.5, 3.5])
    assert ss.count(2.5) == 1, 'count should work with floats'
    assert ss.count(4.5) == 0, 'count should return 0 for absent float'

def test_count_with_tuples():
    """Test count with tuple values."""
    ss = SortedSet([(1, 2), (3, 4), (5, 6)])
    assert ss.count((3, 4)) == 1, 'count should work with tuples'
    assert ss.count((7, 8)) == 0, 'count should return 0 for absent tuple'
