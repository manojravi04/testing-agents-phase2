from sortedcontainers import SortedDict

def test_update_empty_sd_with_dict_arg():
    """Test update on empty SortedDict with dict argument - uses fast path."""
    sd = SortedDict()
    sd.update({'a': 1, 'b': 2})
    assert len(sd) == 2
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert list(sd.keys()) == ['a', 'b']

def test_update_existing_sd_with_single_dict_arg():
    """Test update on non-empty SortedDict with single dict - uses pairs=args[0] path."""
    sd = SortedDict([('a', 1)])
    sd.update({'b': 2})
    assert len(sd) == 2
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert list(sd.keys()) == ['a', 'b']

def test_update_existing_sd_with_kwargs():
    """Test update on non-empty SortedDict with kwargs - uses dict(*args, **kwargs) path."""
    sd = SortedDict([('a', 1)])
    sd.update(b=2, c=3)
    assert len(sd) == 3
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert list(sd.keys()) == ['a', 'b', 'c']

def test_update_existing_sd_with_mixed_args_kwargs():
    """Test update on non-empty SortedDict with both args and kwargs."""
    sd = SortedDict([('a', 1)])
    sd.update({'b': 2}, c=3)
    assert len(sd) == 3
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert list(sd.keys()) == ['a', 'b', 'c']

def test_update_overwrite_existing_key():
    """Test update overwrites existing keys."""
    sd = SortedDict([('a', 1), ('b', 2)])
    sd.update({'a': 100, 'c': 3})
    assert len(sd) == 3
    assert sd['a'] == 100
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert list(sd.keys()) == ['a', 'b', 'c']

def test_update_threshold_small_self_large_pairs():
    """Test update when self is small and pairs is large - uses fast path."""
    sd = SortedDict([('a', 1)])
    pairs = {f'key{i}': i for i in range(100)}
    sd.update(pairs)
    assert len(sd) == 101
    assert sd['a'] == 1
    for i in range(100):
        assert sd[f'key{i}'] == i
    keys = list(sd.keys())
    assert keys == sorted(keys)

def test_update_empty_pairs():
    """Test update with empty dict."""
    sd = SortedDict([('a', 1)])
    sd.update({})
    assert len(sd) == 1
    assert sd['a'] == 1
    assert list(sd.keys()) == ['a']

def test_update_empty_args_and_kwargs():
    """Test update with no arguments."""
    sd = SortedDict([('a', 1)])
    sd.update()
    assert len(sd) == 1
    assert sd['a'] == 1
    assert list(sd.keys()) == ['a']
