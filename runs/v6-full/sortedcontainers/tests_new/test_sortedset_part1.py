# line 209: reached by value in ss; documented result: True when value in set, False otherwise
# line 400: reached by ss.count(value); documented result: 1 when value in set, 0 otherwise

import pytest
from sortedcontainers.sortedset import SortedSet


def test_contains_true():
    """Test that __contains__ returns True for values in the set."""
    ss = SortedSet([1, 2, 3])
    assert 1 in ss


def test_contains_false():
    """Test that __contains__ returns False for values not in the set."""
    ss = SortedSet([1, 2, 3])
    assert 4 not in ss




def test_count_not_in_set():
    """Test that count returns 0 for values not in the set."""
    ss = SortedSet([1, 2, 3])
    assert ss.count(4) == 0


def test_count_empty_set():
    """Test that count returns 0 for empty set."""
    ss = SortedSet()
    assert ss.count(1) == 0






def test_count_different_values():
    """Test that count returns 0 for different values."""
    ss = SortedSet([1, 2, 3])
    assert ss.count(4) == 0
    assert ss.count(5) == 0
    assert ss.count(100) == 0


def test_contains_with_empty_set():
    """Test that __contains__ returns False for empty set."""
    ss = SortedSet()
    assert 1 not in ss
    assert 2 not in ss


def test_contains_after_add():
    """Test that __contains__ returns True after adding."""
    ss = SortedSet()
    ss.add(1)
    assert 1 in ss
    assert 2 not in ss


def test_contains_after_remove():
    """Test that __contains__ returns False after removing."""
    ss = SortedSet([1, 2, 3])
    ss.remove(2)
    assert 2 not in ss
    assert 1 in ss
    assert 3 in ss




def test_count_after_remove():
    """Test that count returns 0 after removing."""
    ss = SortedSet([1, 2, 3])
    ss.remove(2)
    assert ss.count(2) == 0
    assert ss.count(1) == 1


def test_contains_with_duplicates():
    """Test that __contains__ works with duplicate values."""
    ss = SortedSet([1, 1, 2, 2])
    assert 1 in ss
    assert 2 in ss
    assert 3 not in ss


def test_count_with_duplicates():
    """Test that count returns 1 even with duplicates."""
    ss = SortedSet([1, 1, 2, 2])
    assert ss.count(1) == 1
    assert ss.count(2) == 1
    assert ss.count(3) == 0
