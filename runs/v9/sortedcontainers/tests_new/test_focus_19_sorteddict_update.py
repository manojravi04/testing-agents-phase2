import pytest
from sortedcontainers import SortedDict

def test_update_empty_dict():
    """Test update with empty dict on non-empty SortedDict."""
    sd = SortedDict([('a', 1), ('b', 2)])
    sd.update({})
    assert len(sd) == 2
    assert list(sd.keys()) == ['a', 'b']
    assert sd['a'] == 1
    assert sd['b'] == 2

def test_update_single_dict_arg():
    """Test update with single dict argument - should use pairs = args[0]."""
    sd = SortedDict([('a', 1)])
    sd.update({'b': 2, 'c': 3})
    assert len(sd) == 3
    assert list(sd.keys()) == ['a', 'b', 'c']
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3

def test_update_with_kwargs():
    """Test update with keyword arguments - should use pairs = dict(*args, **kwargs)."""
    sd = SortedDict([('a', 1)])
    sd.update(b=2, c=3)
    assert len(sd) == 3
    assert list(sd.keys()) == ['a', 'b', 'c']
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3

def test_update_empty_args_and_kwargs():
    """Test update with no arguments."""
    sd = SortedDict([('a', 1)])
    sd.update()
    assert len(sd) == 1
    assert list(sd.keys()) == ['a']
    assert sd['a'] == 1

def test_update_overwrites_existing():
    """Test update overwrites existing keys."""
    sd = SortedDict([('a', 1), ('b', 2), ('c', 3)])
    sd.update({'b': 20, 'd': 4})
    assert len(sd) == 4
    assert list(sd.keys()) == ['a', 'b', 'c', 'd']
    assert sd['a'] == 1
    assert sd['b'] == 20
    assert sd['c'] == 3
    assert sd['d'] == 4

def test_update_empty_sorteddict():
    """Test update on empty SortedDict - should take early return path."""
    sd = SortedDict()
    sd.update({'a': 1, 'b': 2})
    assert len(sd) == 2
    assert list(sd.keys()) == ['a', 'b']
    assert sd['a'] == 1
    assert sd['b'] == 2

def test_update_single_tuple_arg():
    """Test update with single tuple argument (iterable of pairs)."""
    sd = SortedDict([('a', 1)])
    sd.update([('b', 2), ('c', 3)])
    assert len(sd) == 3
    assert list(sd.keys()) == ['a', 'b', 'c']
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3

def test_update_single_list_arg():
    """Test update with single list argument (iterable of pairs)."""
    sd = SortedDict([('a', 1)])
    sd.update([('b', 2), ('c', 3)])
    assert len(sd) == 3
    assert list(sd.keys()) == ['a', 'b', 'c']
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3

def test_update_mixed_args_and_kwargs():
    """Test update with both args and kwargs - should use pairs = dict(*args, **kwargs)."""
    sd = SortedDict([('a', 1)])
    sd.update([('b', 2)], c=3)
    assert len(sd) == 3
    assert list(sd.keys()) == ['a', 'b', 'c']
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3

def test_update_dict_with_two_args():
    """Test update with two dict args - should merge them."""
    sd = SortedDict([('a', 1)])
    sd.update({'b': 2}, c=3)
    assert len(sd) == 3
    assert list(sd.keys()) == ['a', 'b', 'c']
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3
