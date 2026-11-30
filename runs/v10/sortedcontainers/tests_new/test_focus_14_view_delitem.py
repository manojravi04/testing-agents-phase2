import pytest
from sortedcontainers import SortedDict

def test_view_delitem_single_index():
    """Test deleting single index (non-slice) - existing path"""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    view = sd.keys()
    del view[1]
    assert sd == SortedDict({'a': 1, 'c': 3})

def test_view_delitem_negative_single_index():
    """Test deleting with negative single index - existing path"""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    view = sd.keys()
    del view[-1]
    assert sd == SortedDict({'a': 1, 'b': 2})
