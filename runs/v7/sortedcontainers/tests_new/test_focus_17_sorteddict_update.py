import pytest
from sortedcontainers import SortedDict


def test_update_empty_with_dict():
    """Test update on empty SortedDict with a single dict argument."""
    sd = SortedDict()
    sd.update({'c': 3, 'a': 1, 'b': 2})
    # Empty dict triggers dict.update() then _list_update()
    # Keys should be sorted: a, b, c
    assert len(sd) == 3
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert list(sd.keys()) == ['a', 'b', 'c']


def test_update_empty_with_kwargs():
    """Test update on empty SortedDict with keyword arguments."""
    sd = SortedDict()
    sd.update(a=1, b=2, c=3)
    # Empty dict triggers dict.update() then _list_update()
    assert len(sd) == 3
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert list(sd.keys()) == ['a', 'b', 'c']


def test_update_nonempty_with_dict():
    """Test update on non-empty SortedDict with dict argument."""
    sd = SortedDict([('a', 1), ('b', 2)])
    sd.update({'c': 3, 'd': 4})
    # 10 * len(pairs) = 10 * 2 = 20, len(self) = 2, so 20 > 2 triggers bulk update
    # Keys should be sorted: a, b, c, d
    assert len(sd) == 4
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert sd['d'] == 4
    assert list(sd.keys()) == ['a', 'b', 'c', 'd']


def test_update_nonempty_with_kwargs():
    """Test update on non-empty SortedDict with keyword arguments."""
    sd = SortedDict([('a', 1), ('b', 2)])
    sd.update(c=3, d=4)
    # kwargs is not empty, so pairs = dict(*args, **kwargs) = {}
    # Wait, args is empty, so dict(*args, **kwargs) = dict() = {}
    # Actually kwargs is not empty, so we go to else branch
    # pairs = dict(*args, **kwargs) = dict(c=3, d=4)
    # 10 * len(pairs) = 10 * 2 = 20, len(self) = 2, so 20 > 2
    assert len(sd) == 4
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert sd['d'] == 4
    assert list(sd.keys()) == ['a', 'b', 'c', 'd']


def test_update_boundary_10_equal():
    """Test update when 10 * len(pairs) equals len(self)."""
    # When 10 * len(pairs) == len(self), the condition (10 * len(pairs)) > len(self) is False
    # So it should use _setitem() for each pair
    sd = SortedDict([('a', 1), ('b', 2), ('c', 3), ('d', 4), ('e', 5)])
    # len(self) = 5, so we need 10 * len(pairs) <= 5, meaning len(pairs) <= 0.5
    # So len(pairs) = 1 would make 10 * 1 = 10 > 5, triggering bulk update
    # len(pairs) = 0 would make 10 * 0 = 0 <= 5, using _setitem()
    # But we need at least one pair to test
    # Let's use len(self) = 10, and len(pairs) = 1
    # 10 * 1 = 10, 10 > 10 is False, so _setitem() path
    sd2 = SortedDict([(str(i), i) for i in range(10)])
    sd2.update({'z': 100})
    # 10 * 1 = 10, len(self) = 10, 10 > 10 is False, uses _setitem()
    assert len(sd2) == 11
    assert sd2['z'] == 100
    assert list(sd2.keys()) == [str(i) for i in range(10)] + ['z']


def test_update_boundary_just_over():
    """Test update when 10 * len(pairs) is just over len(self)."""
    # When 10 * len(pairs) > len(self), uses bulk update
    sd = SortedDict([(str(i), i) for i in range(10)])
    # len(self) = 10, need 10 * len(pairs) > 10, so len(pairs) >= 2
    sd.update({'z': 100, 'y': 200})
    # 10 * 2 = 20 > 10, triggers bulk update
    assert len(sd) == 12
    assert sd['z'] == 100
    assert sd['y'] == 200
    assert list(sd.keys()) == [str(i) for i in range(10)] + ['y', 'z']


def test_update_boundary_just_under():
    """Test update when 10 * len(pairs) is just under or equal to len(self)."""
    # When 10 * len(pairs) <= len(self), uses _setitem()
    sd = SortedDict([(str(i), i) for i in range(10)])
    # len(self) = 10, need 10 * len(pairs) <= 10, so len(pairs) <= 1
    sd.update({'z': 100})
    # 10 * 1 = 10, 10 > 10 is False, uses _setitem()
    assert len(sd) == 11
    assert sd['z'] == 100
    assert list(sd.keys()) == [str(i) for i in range(10)] + ['z']


def test_update_overwrite_existing():
    """Test that update overwrites existing keys."""
    sd = SortedDict([('a', 1), ('b', 2)])
    sd.update({'a': 100, 'b': 200})
    # Both keys exist, should be overwritten
    assert len(sd) == 2
    assert sd['a'] == 100
    assert sd['b'] == 200
    # Keys should still be sorted
    assert list(sd.keys()) == ['a', 'b']


def test_update_with_iterable_of_pairs():
    """Test update with iterable of pairs (not a dict)."""
    sd = SortedDict([('a', 1), ('b', 2)])
    sd.update([('c', 3), ('d', 4)])
    # args is not empty, kwargs is empty, len(args) == 1, but args[0] is not a dict
    # So pairs = dict(*args, **kwargs) = dict([('c', 3), ('d', 4)])
    # 10 * 2 = 20 > 2, triggers bulk update
    assert len(sd) == 4
    assert sd['c'] == 3
    assert sd['d'] == 4
    assert list(sd.keys()) == ['a', 'b', 'c', 'd']