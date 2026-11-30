import pytest
from sortedcontainers import SortedDict

def test_view_delitem_empty_keys():
    """Test deleting from empty keys view raises IndexError."""
    sd = SortedDict()
    view = sd.keys()
    with pytest.raises(IndexError):
        del view[0]

def test_view_delitem_single_item_keys():
    """Test deleting the only item from keys view."""
    sd = SortedDict({'a': 1})
    view = sd.keys()
    del view[0]
    assert sd == SortedDict({})

def test_view_delitem_multiple_consecutive():
    """Test multiple consecutive deletions."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5})
    view = sd.keys()
    del view[0]
    del view[0]
    del view[-1]
    assert sd == SortedDict({'c': 3, 'd': 4})

def test_view_delitem_values():
    """Test deleting from values view."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    view = sd.values()
    del view[1]
    assert sd == SortedDict({'a': 1, 'c': 3})

def test_view_delitem_items():
    """Test deleting from items view."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    view = sd.items()
    del view[1]
    assert sd == SortedDict({'a': 1, 'c': 3})

def test_view_delitem_slice_with_step():
    """Test deleting slice with step."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5})
    view = sd.keys()
    del view[1:5:2]
    assert sd == SortedDict({'a': 1, 'c': 3, 'e': 5})

def test_view_delitem_slice_from_end():
    """Test deleting slice starting from end."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5})
    view = sd.keys()
    del view[-3:]
    assert sd == SortedDict({'a': 1, 'b': 2})
