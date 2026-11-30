import pytest
from sortedcontainers.sortedset import SortedSet


def test_contains_true():
    """Test that __contains__ returns True for values in the set.
    
    From the docstring:
    >>> ss = SortedSet([1, 2, 3, 4, 5])
    >>> 3 in ss
    True
    """
    ss = SortedSet([1, 2, 3, 4, 5])
    assert 3 in ss


def test_contains_false():
    """Test that __contains__ returns False for values not in the set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    assert 6 not in ss




def test_count_not_found():
    """Test that count returns 0 for values not found in the set.
    
    The count method should return 0 when a value is not in the set,
    not 1.
    """
    ss = SortedSet([1, 2, 3, 4, 5])
    assert ss.count(6) == 0


def test_count_zero_not_found():
    """Test that count returns 0 for non-existent value in empty set."""
    ss = SortedSet()
    assert ss.count(1) == 0


def test_contains_empty_set():
    """Test that __contains__ returns False for empty set."""
    ss = SortedSet()
    assert 1 not in ss


def test_contains_after_remove():
    """Test that __contains__ works after remove."""
    ss = SortedSet([1, 2, 3])
    ss.remove(2)
    assert 2 not in ss


def test_contains_after_discard():
    """Test that __contains__ works after discard."""
    ss = SortedSet([1, 2, 3])
    ss.discard(2)
    assert 2 not in ss


def test_contains_after_clear():
    """Test that __contains__ returns False after clear."""
    ss = SortedSet([1, 2, 3])
    ss.clear()
    assert 1 not in ss




def test_count_after_update():
    """Test that count works after update."""
    ss = SortedSet([1, 2, 3])
    ss.update([4, 5, 6])
    assert ss.count(4) == 1
    assert ss.count(7) == 0


def test_count_after_difference():
    """Test that count works with difference operation."""
    ss = SortedSet([1, 2, 3, 4, 5])
    diff = ss.difference([3, 4, 5])
    assert diff.count(3) == 0
    assert diff.count(1) == 1


def test_count_after_union():
    """Test that count works with union operation."""
    ss1 = SortedSet([1, 2, 3])
    ss2 = SortedSet([3, 4, 5])
    union = ss1.union(ss2)
    assert union.count(3) == 1
    assert union.count(6) == 0


def test_count_after_intersection():
    """Test that count works with intersection operation."""
    ss1 = SortedSet([1, 2, 3])
    ss2 = SortedSet([3, 4, 5])
    intersection = ss1.intersection(ss2)
    assert intersection.count(3) == 1
    assert intersection.count(1) == 0


def test_count_after_symmetric_difference():
    """Test that count works with symmetric difference operation."""
    ss1 = SortedSet([1, 2, 3])
    ss2 = SortedSet([3, 4, 5])
    sym_diff = ss1.symmetric_difference(ss2)
    assert sym_diff.count(3) == 0
    assert sym_diff.count(1) == 1


def test_contains_with_bisect():
    """Test that __contains__ works with bisect_left."""
    ss = SortedSet([1, 2, 3, 4, 5])
    idx = ss.bisect_left(3)
    assert ss[idx] == 3
    assert 3 in ss


def test_contains_single_element():
    """Test that __contains__ works with single element set."""
    ss = SortedSet([42])
    assert 42 in ss
    assert 41 not in ss
