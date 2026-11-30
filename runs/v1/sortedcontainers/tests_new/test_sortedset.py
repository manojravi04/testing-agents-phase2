# -*- coding: utf-8 -*-

from .context import sortedcontainers
from sortedcontainers import SortedSet
import pytest

def test_init():
    """Test that SortedSet initializes correctly."""
    ss = SortedSet([3, 1, 2, 5, 4])
    assert list(ss) == [1, 2, 3, 4, 5]

def test_init_with_key():
    """Test that SortedSet can be initialized with a key function."""
    from operator import neg
    ss = SortedSet([3, 1, 2, 5, 4], key=neg)
    assert list(ss) == [5, 4, 3, 2, 1]

def test_add():
    """Test that add correctly adds values."""
    ss = SortedSet()
    ss.add(3)
    ss.add(1)
    ss.add(2)
    assert list(ss) == [1, 2, 3]

def test_add_duplicates():
    """Test that add does not add duplicates."""
    ss = SortedSet()
    ss.add(1)
    ss.add(1)
    ss.add(1)
    assert len(ss) == 1
    assert list(ss) == [1]

def test_discard():
    """Test that discard removes a value if present."""
    ss = SortedSet([1, 2, 3])
    ss.discard(2)
    assert list(ss) == [1, 3]

def test_discard_missing():
    """Test that discard does nothing if value not present."""
    ss = SortedSet([1, 2, 3])
    ss.discard(5)
    assert list(ss) == [1, 2, 3]

def test_remove():
    """Test that remove removes a value if present."""
    ss = SortedSet([1, 2, 3])
    ss.remove(2)
    assert list(ss) == [1, 3]

def test_remove_missing():
    """Test that remove raises ValueError if value not present."""
    ss = SortedSet([1, 2, 3])
    with pytest.raises(ValueError):
        ss.remove(5)

def test_clear():
    """Test that clear empties the set."""
    ss = SortedSet([1, 2, 3])
    ss.clear()
    assert len(ss) == 0

def test_pop():
    """Test that pop removes and returns the last value."""
    ss = SortedSet([1, 2, 3])
    assert ss.pop() == 3
    assert list(ss) == [1, 2]

def test_pop_empty():
    """Test that pop on empty set raises IndexError."""
    ss = SortedSet()
    with pytest.raises(IndexError):
        ss.pop()

def test_contains():
    """Test that __contains__ works correctly."""
    ss = SortedSet([1, 2, 3])
    assert 2 in ss
    assert 5 not in ss

def test_getitem():
    """Test that __getitem__ returns values in sorted order."""
    ss = SortedSet([1, 2, 3])
    assert ss[0] == 1
    assert ss[1] == 2
    assert ss[2] == 3

def test_delitem():
    """Test that __delitem__ removes a value by index."""
    ss = SortedSet([1, 2, 3, 4, 5])
    del ss[2]
    assert list(ss) == [1, 2, 4, 5]

def test_len():
    """Test that __len__ returns correct length."""
    ss = SortedSet([1, 2, 3])
    assert len(ss) == 3

def test_iter():
    """Test that iteration returns values in sorted order."""
    ss = SortedSet([3, 1, 2])
    assert list(ss) == [1, 2, 3]

def test_reversed():
    """Test that __reversed__ returns values in reverse order."""
    ss = SortedSet([1, 2, 3])
    assert list(reversed(ss)) == [3, 2, 1]

def test_copy():
    """Test that copy creates a shallow copy."""
    ss = SortedSet([1, 2, 3])
    ss_copy = ss.copy()
    assert ss == ss_copy
    ss.add(4)
    assert 4 not in ss_copy

def test_count():
    """Test that count returns the number of occurrences."""
    ss = SortedSet([1, 2, 2, 3])
    assert ss.count(2) == 2
    assert ss.count(5) == 0

def test_difference():
    """Test that difference returns values in ss but not in other."""
    ss1 = SortedSet([1, 2, 3])
    ss2 = SortedSet([2, 3, 4])
    diff = ss1.difference(ss2)
    assert list(diff) == [1]

def test_difference_update():
    """Test that difference_update removes values in other."""
    ss1 = SortedSet([1, 2, 3])
    ss2 = SortedSet([2, 3])
    ss1.difference_update(ss2)
    assert list(ss1) == [1]

def test_intersection():
    """Test that intersection returns common values."""
    ss1 = SortedSet([1, 2, 3])
    ss2 = SortedSet([2, 3, 4])
    inter = ss1.intersection(ss2)
    assert list(inter) == [2, 3]

def test_intersection_update():
    """Test that intersection_update keeps only common values."""
    ss1 = SortedSet([1, 2, 3])
    ss2 = SortedSet([2, 3])
    ss1.intersection_update(ss2)
    assert list(ss1) == [2, 3]

def test_symmetric_difference():
    """Test that symmetric_difference returns values in either but not both."""
    ss1 = SortedSet([1, 2, 3])
    ss2 = SortedSet([3, 4])
    sym = ss1.symmetric_difference(ss2)
    assert list(sym) == [1, 2, 4]

def test_symmetric_difference_update():
    """Test that symmetric_difference_update updates with symmetric difference."""
    ss1 = SortedSet([1, 2, 3])
    ss2 = SortedSet([3, 4])
    ss1.symmetric_difference_update(ss2)
    assert list(ss1) == [1, 2, 4]

def test_union():
    """Test that union returns all unique values from both."""
    ss1 = SortedSet([1, 2, 3])
    ss2 = SortedSet([3, 4])
    union = ss1.union(ss2)
    assert list(union) == [1, 2, 3, 4]

def test_update():
    """Test that update adds values from other set."""
    ss1 = SortedSet([1, 2])
    ss2 = SortedSet([3, 4])
    ss1.update(ss2)
    assert list(ss1) == [1, 2, 3, 4]

def test_isdisjoint():
    """Test that isdisjoint returns True if no common elements."""
    ss1 = SortedSet([1, 2])
    ss2 = SortedSet([3, 4])
    assert ss1.isdisjoint(ss2) is True
    ss3 = SortedSet([1, 2, 3])
    assert ss1.isdisjoint(ss3) is False

def test_issubset():
    """Test that issubset returns True if all elements are in other."""
    ss1 = SortedSet([1, 2])
    ss2 = SortedSet([1, 2, 3])
    assert ss1.issubset(ss2) is True
    assert ss2.issubset(ss1) is False

def test_issuperset():
    """Test that issuperset returns True if all elements of other are in self."""
    ss1 = SortedSet([1, 2])
    ss2 = SortedSet([1, 2, 3])
    assert ss2.issuperset(ss1) is True
    assert ss1.issuperset(ss2) is False

def test_repr():
    """Test that __repr__ returns a string representation."""
    ss = SortedSet([1, 2, 3])
    repr_str = repr(ss)
    assert 'SortedSet' in repr_str
    assert '1' in repr_str
    assert '2' in repr_str
    assert '3' in repr_str
