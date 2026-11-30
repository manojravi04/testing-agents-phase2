import pytest
from sortedcontainers import SortedDict


def test_update_empty_with_no_args():
    """Test update on empty SortedDict with no arguments."""
    sd = SortedDict()
    sd.update()
    assert len(sd) == 0


def test_update_empty_with_kwargs():
    """Test update on empty SortedDict with keyword arguments."""
    sd = SortedDict()
    sd.update(a=1, b=2)
    assert len(sd) == 2
    assert sd['a'] == 1
    assert sd['b'] == 2


def test_update_empty_with_dict_arg():
    """Test update on empty SortedDict with a dict argument."""
    sd = SortedDict()
    sd.update({'x': 10, 'y': 20})
    assert len(sd) == 2
    assert sd['x'] == 10
    assert sd['y'] == 20


def test_update_empty_with_pairs_iterable():
    """Test update on empty SortedDict with iterable of pairs."""
    sd = SortedDict()
    sd.update([('p', 100), ('q', 200)])
    assert len(sd) == 2
    assert sd['p'] == 100
    assert sd['q'] == 200


def test_update_nonempty_with_no_args():
    """Test update on non-empty SortedDict with no arguments."""
    sd = SortedDict({'a': 1})
    sd.update()
    assert len(sd) == 1
    assert sd['a'] == 1


def test_update_nonempty_with_kwargs_only():
    """Test update on non-empty SortedDict with kwargs only (len(args)==0)."""
    sd = SortedDict({'a': 1})
    sd.update(b=2, c=3)
    assert len(sd) == 3
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3


def test_update_nonempty_with_two_args():
    """Test update on non-empty SortedDict with two args (len(args)==2)."""
    sd = SortedDict({'a': 1})
    sd.update({'b': 2}, c=3)
    assert len(sd) == 3
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3


def test_update_nonempty_with_dict_and_kwargs():
    """Test update on non-empty SortedDict with dict arg and kwargs."""
    sd = SortedDict({'a': 1})
    sd.update({'b': 2}, c=3)
    assert len(sd) == 3
    assert sorted(sd.keys()) == ['a', 'b', 'c']


def test_update_nonempty_with_non_dict_arg():
    """Test update on non-empty SortedDict with non-dict arg (iterable of pairs)."""
    sd = SortedDict({'a': 1})
    sd.update([('x', 10), ('y', 20)])
    assert len(sd) == 3
    assert sd['x'] == 10
    assert sd['y'] == 20


def test_update_overwrites_existing():
    """Test that update overwrites existing items."""
    sd = SortedDict({'a': 1, 'b': 2})
    sd.update({'a': 100})
    assert len(sd) == 2
    assert sd['a'] == 100
    assert sd['b'] == 2


def test_update_maintains_sorted_order():
    """Test that update maintains sorted key order."""
    sd = SortedDict({'c': 3, 'a': 1, 'b': 2})
    sd.update({'z': 4, 'y': 5})
    assert sorted(sd.keys()) == ['a', 'b', 'c', 'y', 'z']


def test_update_with_empty_dict_arg():
    """Test update with empty dict as argument."""
    sd = SortedDict({'a': 1})
    sd.update({})
    assert len(sd) == 1
    assert sd['a'] == 1


def test_update_with_empty_iterable():
    """Test update with empty iterable of pairs."""
    sd = SortedDict({'a': 1})
    sd.update([])
    assert len(sd) == 1
    assert sd['a'] == 1