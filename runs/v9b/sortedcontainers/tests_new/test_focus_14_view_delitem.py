import pytest
from sortedcontainers import SortedDict

def test_view_delitem_slice_all():
    """Test deleting all items with slice [:].
    
    From docstring: del view[:] should clear the entire SortedDict.
    """
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    view = sd.keys()
    del view[:]
    assert dict(sd) == {}

def test_view_delitem_slice_partial():
    """Test deleting partial items with slice [1:3].
    
    From docstring: supports slicing.
    Steps: ['a', 'b', 'c'] -> del [1:3] removes 'b', 'c' -> ['a']
    """
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    view = sd.keys()
    del view[1:3]
    assert dict(sd) == {'a': 1}

def test_view_delitem_slice_step():
    """Test deleting with step in slice.
    
    Steps: ['a', 'b', 'c', 'd'] -> del [::2] removes 'a', 'c' -> ['b', 'd']
    """
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3, 'd': 4})
    view = sd.keys()
    del view[::2]
    assert dict(sd) == {'b': 2, 'd': 4}

def test_view_delitem_single_index():
    """Test single index deletion.
    
    From docstring: del view[0] removes first item.
    Steps: ['a', 'b', 'c'] -> del [0] removes 'a' -> ['b', 'c']
    """
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    view = sd.keys()
    del view[0]
    assert dict(sd) == {'b': 2, 'c': 3}

def test_view_delitem_negative_index():
    """Test negative index deletion.
    
    From docstring: del view[-1] removes last item.
    Steps: ['a', 'b', 'c'] -> del [-1] removes 'c' -> ['a', 'b']
    """
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    view = sd.keys()
    del view[-1]
    assert dict(sd) == {'a': 1, 'b': 2}

def test_view_delitem_values_view():
    """Test deletion on values view.
    
    The _view_delitem is used by values() view as well.
    Steps: {'a': 1, 'b': 2, 'c': 3}.values() = [1, 2, 3]
    del [0] removes value 1 -> {'b': 2, 'c': 3}
    """
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    view = sd.values()
    del view[0]
    assert dict(sd) == {'b': 2, 'c': 3}

def test_view_delitem_items_view():
    """Test deletion on items view.
    
    The _view_delitem is used by items() view as well.
    Steps: {'a': 1, 'b': 2, 'c': 3}.items() = [('a', 1), ('b', 2), ('c', 3)]
    del [0] removes ('a', 1) -> {'b': 2, 'c': 3}
    """
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    view = sd.items()
    del view[0]
    assert dict(sd) == {'b': 2, 'c': 3}

def test_view_delitem_slice_empty():
    """Test slice deletion on empty view.
    
    Steps: empty SortedDict -> del [:] should do nothing
    """
    sd = SortedDict()
    view = sd.keys()
    del view[:]
    assert dict(sd) == {}

def test_view_delitem_slice_out_of_range():
    """Test slice deletion with out-of-range indices.
    
    Steps: ['a', 'b', 'c'] -> del [2:5] should remove only 'c' (indices 2,3,4 but 3,4 out of range)
    """
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    view = sd.keys()
    del view[2:5]
    assert dict(sd) == {'a': 1, 'b': 2}

def test_view_delitem_index_error():
    """Test IndexError on out-of-range single index.
    
    From docstring: :raises IndexError: if index out of range
    """
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    view = sd.keys()
    with pytest.raises(IndexError):
        del view[10]
