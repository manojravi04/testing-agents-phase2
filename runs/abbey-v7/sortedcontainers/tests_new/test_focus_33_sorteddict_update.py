import pytest
from sortedcontainers import SortedDict

def test_update_with_kwargs():
    """Test update with keyword arguments."""
    sd = SortedDict()
    sd.update(x=10, y=20)
    assert len(sd) == 2
    assert sd['x'] == 10
    assert sd['y'] == 20
    assert list(sd.keys()) == ['x', 'y']

def test_update_with_iterable_of_pairs():
    """Test update with iterable of pairs."""
    sd = SortedDict()
    sd.update([('c', 3), ('d', 4)])
    assert len(sd) == 2
    assert sd['c'] == 3
    assert sd['d'] == 4
    assert list(sd.keys()) == ['c', 'd']

def test_update_with_zero_args():
    """Test update with no arguments (boundary: len(args) == 0)."""
    sd = SortedDict({'a': 1})
    sd.update()
    assert len(sd) == 1
    assert sd['a'] == 1
    assert list(sd.keys()) == ['a']

def test_update_with_two_args():
    """Test update with two arguments (boundary: len(args) == 2)."""
    sd = SortedDict()
    sd.update({'a': 1}, b=2)
    assert len(sd) == 2
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert list(sd.keys()) == ['a', 'b']

def test_update_overwrites_existing_items():
    """Test that update overwrites existing items as per documentation."""
    sd = SortedDict({'a': 1, 'b': 2})
    sd.update({'a': 10, 'c': 3})
    assert len(sd) == 3
    assert sd['a'] == 10
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert list(sd.keys()) == ['a', 'b', 'c']

def test_update_maintains_sorted_order():
    """Test that update maintains sorted key order."""
    sd = SortedDict({'z': 1, 'a': 2})
    sd.update({'m': 3, 'b': 4})
    assert list(sd.keys()) == ['a', 'b', 'm', 'z']
    assert sd['a'] == 2
    assert sd['b'] == 4
    assert sd['m'] == 3
    assert sd['z'] == 1
