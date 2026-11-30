from sortedcontainers import SortedDict

def test_update_zero_args():
    """Test update with no arguments - should handle gracefully."""
    sd = SortedDict([('a', 1)])
    sd.update()
    assert len(sd) == 1
    assert sd['a'] == 1
    assert list(sd.keys()) == ['a']

def test_update_one_list_arg():
    """Test update with one list argument - tests args[0] not being dict."""
    sd = SortedDict([('a', 1)])
    sd.update([('b', 2), ('c', 3)])
    assert len(sd) == 3
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert list(sd.keys()) == ['a', 'b', 'c']

def test_update_kwargs_only():
    """Test update with only keyword arguments - tests len(args) == 0."""
    sd = SortedDict([('a', 1)])
    sd.update(b=2, c=3)
    assert len(sd) == 3
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert list(sd.keys()) == ['a', 'b', 'c']

def test_update_kwargs_with_empty_dict_arg():
    """Test update with empty dict and kwargs - tests boundary."""
    sd = SortedDict([('a', 1)])
    sd.update({}, b=2)
    assert len(sd) == 2
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert list(sd.keys()) == ['a', 'b']
