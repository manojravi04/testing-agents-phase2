import pytest
from sortedcontainers import SortedDict

def test_delitem_single_positive_index():
    """Test deletion by positive index on sorted dict keys view."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    view = sd.keys()
    del view[0]
    assert list(sd.keys()) == ['b', 'c']
    assert sd == {'b': 2, 'c': 3}

def test_delitem_single_negative_index():
    """Test deletion by negative index on sorted dict keys view."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    view = sd.keys()
    del view[-1]
    assert list(sd.keys()) == ['a', 'b']
    assert sd == {'a': 1, 'b': 2}

def test_delitem_full_slice():
    """Test deletion with full slice removes all items from view."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    view = sd.keys()
    del view[:]
    assert list(sd.keys()) == []
    assert sd == {}

def test_delitem_partial_slice():
    """Test deletion with partial slice removes middle items."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3, 'd': 4})
    view = sd.keys()
    del view[1:3]
    assert list(sd.keys()) == ['a', 'd']
    assert sd == {'a': 1, 'd': 4}

def test_delitem_out_of_range_single_index():
    """Test that out of range single index raises IndexError."""
    sd = SortedDict({'a': 1, 'b': 2})
    view = sd.keys()
    with pytest.raises(IndexError):
        del view[10]

def test_delitem_from_empty_view():
    """Test that deletion from empty view raises IndexError."""
    sd = SortedDict()
    view = sd.keys()
    with pytest.raises(IndexError):
        del view[0]

def test_delitem_multiple_operations_sequence():
    """Test multiple deletion operations in sequence."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5})
    view = sd.keys()
    del view[0]
    del view[-1]
    del view[1:3]
    assert list(sd.keys()) == ['b']
    assert sd == {'b': 2}
