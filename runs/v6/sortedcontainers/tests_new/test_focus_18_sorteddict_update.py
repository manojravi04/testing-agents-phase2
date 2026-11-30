from sortedcontainers import SortedDict

def test_update_empty_with_dict():
    """Test update on empty SortedDict with dict argument."""
    sd = SortedDict()
    sd.update({'c': 3, 'a': 1, 'b': 2})
    assert len(sd) == 3
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert list(sd.keys()) == ['a', 'b', 'c']

def test_update_empty_with_kwargs():
    """Test update on empty SortedDict with kwargs."""
    sd = SortedDict()
    sd.update(c=3, a=1, b=2)
    assert len(sd) == 3
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert list(sd.keys()) == ['a', 'b', 'c']

def test_update_empty_with_iterable():
    """Test update on empty SortedDict with iterable of pairs."""
    sd = SortedDict()
    sd.update([('c', 3), ('a', 1), ('b', 2)])
    assert len(sd) == 3
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert list(sd.keys()) == ['a', 'b', 'c']

def test_update_with_single_dict():
    """Test update on non-empty SortedDict with single dict argument."""
    sd = SortedDict([('a', 1), ('b', 2)])
    sd.update({'c': 3})
    assert len(sd) == 3
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert list(sd.keys()) == ['a', 'b', 'c']

def test_update_with_kwargs_nonempty():
    """Test update on non-empty SortedDict with kwargs."""
    sd = SortedDict([('a', 1), ('b', 2)])
    sd.update(c=3)
    assert len(sd) == 3
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert list(sd.keys()) == ['a', 'b', 'c']

def test_update_with_iterable_nonempty():
    """Test update on non-empty SortedDict with iterable of pairs."""
    sd = SortedDict([('a', 1), ('b', 2)])
    sd.update([('c', 3)])
    assert len(sd) == 3
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert list(sd.keys()) == ['a', 'b', 'c']

def test_update_overwrite_existing():
    """Test that update overwrites existing items."""
    sd = SortedDict([('a', 1), ('b', 2)])
    sd.update({'a': 10, 'c': 3})
    assert len(sd) == 3
    assert sd['a'] == 10
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert list(sd.keys()) == ['a', 'b', 'c']

def test_update_threshold_at_boundary_10():
    """Test update when 10 * len(pairs) == len(self) exactly at boundary."""
    sd = SortedDict([(i, i) for i in range(10)])
    sd.update({100: 100})
    assert len(sd) == 11
    assert sd[100] == 100
    assert list(sd.keys()) == list(range(10)) + [100]

def test_update_threshold_past_boundary_11():
    """Test update when 10 * len(pairs) > len(self) just past boundary."""
    sd = SortedDict([(i, i) for i in range(10)])
    sd.update({100: 100, 200: 200})
    assert len(sd) == 12
    assert sd[100] == 100
    assert sd[200] == 200
    assert list(sd.keys()) == list(range(10)) + [100, 200]

def test_update_with_zero_args():
    """Test update with no arguments."""
    sd = SortedDict([('a', 1)])
    sd.update()
    assert len(sd) == 1
    assert sd['a'] == 1
    assert list(sd.keys()) == ['a']

def test_update_with_mixed_args():
    """Test update with dict and kwargs together."""
    sd = SortedDict([('a', 1)])
    sd.update({'b': 2}, c=3)
    assert len(sd) == 3
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert list(sd.keys()) == ['a', 'b', 'c']
