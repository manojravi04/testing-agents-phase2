from sortedcontainers import SortedDict

def key_by_length(x):
    """Key function that returns the length of each key for sorting."""
    return len(x)

def test_init_iterable_no_key_function():
    """Test that iterable is recognized as data, not key function.
    
    When first arg is not callable and not None, it should be treated as data.
    """
    sd = SortedDict([('c', 3), ('a', 1), ('b', 2)])
    assert list(sd.keys()) == ['a', 'b', 'c']
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3

def test_init_empty():
    """Test initialization with no arguments.
    
    Empty dict should have no items and key should be None.
    """
    sd = SortedDict()
    assert len(sd) == 0
    assert sd._key is None
    assert list(sd.keys()) == []

def test_init_kwargs_only():
    """Test initialization with only keyword arguments.
    
    Keyword arguments should be added as items to the dictionary.
    """
    sd = SortedDict(a=1, b=2, c=3)
    assert len(sd) == 3
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert list(sd.keys()) == ['a', 'b', 'c']

def test_init_mapping():
    """Test initialization with a mapping (dict).
    
    Mapping argument provides initial mapping of items.
    """
    sd = SortedDict({'c': 3, 'a': 1, 'b': 2})
    assert len(sd) == 3
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3
    assert list(sd.keys()) == ['a', 'b', 'c']

def test_init_key_function_and_kwargs():
    """Test key function with keyword arguments.
    
    Keyword arguments are added after the key function is set up.
    """
    sd = SortedDict(key_by_length, a=3, b=1, c=2)
    assert list(sd.keys()) == ['a', 'b', 'c']
    assert sd['a'] == 3
    assert sd['b'] == 1
    assert sd['c'] == 2

def test_init_key_function_and_iterable_and_kwargs():
    """Test key function with both iterable and keyword arguments.
    
    According to docstring: "If a key is specified both in the positional 
    argument and as a keyword argument, the value associated with the keyword 
    is stored in the sorted dict."
    """
    sd = SortedDict(key_by_length, [('a', 10), ('b', 20)], a=1, b=2)
    assert len(sd) == 2
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert list(sd.keys()) == ['a', 'b']

def test_init_none_as_first_arg():
    """Test that None as first arg is treated as data, not key function.
    
    The condition checks: args[0] is None or callable(args[0])
    If args[0] is None, it should be treated as data (empty iterable).
    """
    sd = SortedDict(None)
    assert len(sd) == 0
    assert sd._key is None

def test_init_single_key_function():
    """Test key function with single item iterable.
    
    Edge case: minimal data after key function.
    """
    sd = SortedDict(key_by_length, [('a', 1)])
    assert len(sd) == 1
    assert sd['a'] == 1
    assert list(sd.keys()) == ['a']

def test_init_single_keyword():
    """Test with single keyword argument.
    
    Edge case: minimal kwargs.
    """
    sd = SortedDict(a=1)
    assert len(sd) == 1
    assert sd['a'] == 1
    assert list(sd.keys()) == ['a']

def test_init_key_function_with_different_length_keys():
    """Test key function with keys of different lengths.
    
    Keys with different lengths should be sorted by their length.
    """
    sd = SortedDict(key_by_length, [('bb', 2), ('a', 1), ('ccc', 3)])
    assert list(sd.keys()) == ['a', 'bb', 'ccc']
    assert sd['a'] == 1
    assert sd['bb'] == 2
    assert sd['ccc'] == 3

def test_init_key_function_with_kwargs_different_length():
    """Test key function with kwargs where keys have different lengths.
    
    Keyword arguments are added after the key function is set up.
    """
    sd = SortedDict(key_by_length, aa=3, a=1, bbb=2)
    assert list(sd.keys()) == ['a', 'aa', 'bbb']
    assert sd['a'] == 1
    assert sd['aa'] == 3
    assert sd['bbb'] == 2
