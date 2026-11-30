from sortedcontainers import SortedDict

def test_update_empty_with_single_iterable():
    """Test update on empty SortedDict with a single iterable argument."""
    sd = SortedDict()
    sd.update([('x', 1), ('y', 2)])
    assert len(sd) == 2
    assert sd['x'] == 1
    assert sd['y'] == 2

def test_update_nonempty_small_threshold():
    """Test update on non-empty SortedDict where 10*len(pairs) > len(self)."""
    sd = SortedDict([('a', 1), ('b', 2)])
    sd.update({'c': 3, 'd': 4, 'e': 5})
    assert len(sd) == 5
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert sd['d'] == 4
    assert sd['e'] == 5

def test_update_nonempty_large_threshold():
    """Test update on non-empty SortedDict where 10*len(pairs) <= len(self)."""
    sd = SortedDict([(f'k{i}', i) for i in range(100)])
    sd.update({'z': 1000, 'y': 999})
    assert len(sd) == 102
    assert sd['z'] == 1000
    assert sd['y'] == 999

def test_update_zero_args():
    """Test update with no arguments on non-empty SortedDict."""
    sd = SortedDict([('a', 1)])
    sd.update()
    assert len(sd) == 1
    assert sd['a'] == 1

def test_update_with_kwargs_only():
    """Test update with only keyword arguments."""
    sd = SortedDict()
    sd.update(a=1, b=2, c=3)
    assert len(sd) == 3
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3

def test_update_empty_dict_with_kwargs():
    """Test update on empty SortedDict with dict and kwargs."""
    sd = SortedDict()
    sd.update({'x': 1}, y=2)
    assert len(sd) == 2
    assert sd['x'] == 1
    assert sd['y'] == 2

def test_update_overwrites_existing_keys():
    """Test that update overwrites existing keys correctly."""
    sd = SortedDict([('a', 1), ('b', 2), ('c', 3)])
    sd.update({'a': 10, 'b': 20})
    assert len(sd) == 3
    assert sd['a'] == 10
    assert sd['b'] == 20
    assert sd['c'] == 3
