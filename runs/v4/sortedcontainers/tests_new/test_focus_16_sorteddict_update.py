from sortedcontainers import SortedDict


def test_update_empty_with_dict():
    """Test update on empty SortedDict with dict argument."""
    sd = SortedDict()
    sd.update({'a': 1, 'b': 2, 'c': 3})
    assert len(sd) == 3
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert list(sd.keys()) == ['a', 'b', 'c']


def test_update_empty_with_kwargs():
    """Test update on empty SortedDict with keyword arguments."""
    sd = SortedDict()
    sd.update(x=10, y=20, z=30)
    assert len(sd) == 3
    assert sd['x'] == 10
    assert sd['y'] == 20
    assert sd['z'] == 30
    assert list(sd.keys()) == ['x', 'y', 'z']


def test_update_empty_with_iterable():
    """Test update on empty SortedDict with iterable of pairs."""
    sd = SortedDict()
    sd.update([('p', 100), ('q', 200), ('r', 300)])
    assert len(sd) == 3
    assert sd['p'] == 100
    assert sd['q'] == 200
    assert sd['r'] == 300
    assert list(sd.keys()) == ['p', 'q', 'r']


def test_update_nonempty_with_dict():
    """Test update on non-empty SortedDict with dict argument."""
    sd = SortedDict({'a': 1, 'b': 2})
    sd.update({'c': 3, 'd': 4})
    assert len(sd) == 4
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert sd['d'] == 4
    assert list(sd.keys()) == ['a', 'b', 'c', 'd']


def test_update_nonempty_overwrites():
    """Test update on non-empty SortedDict overwrites existing keys."""
    sd = SortedDict({'a': 1, 'b': 2})
    sd.update({'a': 100, 'b': 200})
    assert len(sd) == 2
    assert sd['a'] == 100
    assert sd['b'] == 200
    assert list(sd.keys()) == ['a', 'b']


def test_update_mixed_args_kwargs():
    """Test update on non-empty SortedDict with both args and kwargs."""
    sd = SortedDict({'a': 1})
    sd.update([('b', 2)], c=3)
    assert len(sd) == 3
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert list(sd.keys()) == ['a', 'b', 'c']


def test_update_boundary_small_existing():
    """Test update with small existing dict - should use efficient path."""
    # With 1 existing item and 1 pair: 10 * 1 = 10 > 1, uses dict.update path
    sd = SortedDict({'a': 1})
    sd.update({'b': 2})
    assert len(sd) == 2
    assert list(sd.keys()) == ['a', 'b']


def test_update_boundary_exact_threshold():
    """Test update where 10 * len(pairs) equals len(self) - should use _setitem path."""
    # With 10 existing items and 1 pair: 10 * 1 = 10 > 10? No, uses _setitem path
    sd = SortedDict()
    for i in range(10):
        sd[i] = i
    sd.update({10: 100})
    assert len(sd) == 11
    assert 10 in sd
    assert sd[10] == 100
    assert list(sd.keys()) == list(range(10)) + [10]


def test_update_boundary_just_over_threshold():
    """Test update where 10 * len(pairs) just exceeds len(self) - should use dict.update path."""
    # With 10 existing items and 2 pairs: 10 * 2 = 20 > 10, uses dict.update path
    sd = SortedDict()
    for i in range(10):
        sd[i] = i
    sd.update({10: 100, 11: 101})
    assert len(sd) == 12
    assert 10 in sd
    assert 11 in sd
    assert sd[10] == 100
    assert sd[11] == 101
    assert list(sd.keys()) == list(range(10)) + [10, 11]