import pytest
from sortedcontainers import SortedSet

def test_init_empty_no_args():
    """Test SortedSet initialization with no arguments."""
    ss = SortedSet()
    assert len(ss) == 0
    assert list(ss) == []

def test_init_with_empty_iterable():
    """Test SortedSet initialization with empty iterable."""
    ss = SortedSet([])
    assert len(ss) == 0
    assert list(ss) == []

def test_init_with_duplicates():
    """Test SortedSet initialization with duplicate values."""
    ss = SortedSet([1, 2, 2, 3, 3, 3])
    assert len(ss) == 3
    assert list(ss) == [1, 2, 3]

def test_init_with_single_element():
    """Test SortedSet initialization with single element."""
    ss = SortedSet([42])
    assert len(ss) == 1
    assert list(ss) == [42]
    assert ss[0] == 42

def test_init_with_key_no_iterable():
    """Test SortedSet initialization with key but no iterable."""
    from operator import neg
    ss = SortedSet(key=neg)
    assert len(ss) == 0
    assert list(ss) == []
    assert ss.key == neg
    assert hasattr(ss, 'bisect_key_left')

def test_init_with_string():
    """Test SortedSet initialization with string iterable."""
    ss = SortedSet('abracadabra')
    assert list(ss) == ['a', 'b', 'c', 'd', 'r']
    assert len(ss) == 5

def test_init_preserves_order():
    """Test that SortedSet maintains sorted order after init."""
    ss = SortedSet([10, 20, 5, 15, 8])
    assert list(ss) == [5, 8, 10, 15, 20]
    assert ss[0] == 5
    assert ss[4] == 20
