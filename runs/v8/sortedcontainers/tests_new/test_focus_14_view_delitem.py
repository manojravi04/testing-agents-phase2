import pytest
from sortedcontainers import SortedDict


def test_delitem_slice_removes_all():
    """Test that del view[:] removes all items from sorted dict."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    view = sd.keys()
    del view[:]
    assert sd == {}


def test_delitem_slice_partial():
    """Test that del view[1:2] removes one item from middle."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    view = sd.keys()
    del view[1:2]  # Should remove 'b' (index 1)
    assert sd == {'a': 1, 'c': 3}


def test_delitem_slice_negative():
    """Test that del view[-2:] removes items from end."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    view = sd.keys()
    del view[-2:]  # Should remove 'b' and 'c'
    assert sd == {'a': 1}


def test_delitem_slice_first_two():
    """Test that del view[:2] removes first two items."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3, 'd': 4})
    view = sd.keys()
    del view[:2]  # Should remove 'a' and 'b'
    assert sd == {'c': 3, 'd': 4}


def test_delitem_single_index():
    """Test that del view[0] removes first item."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    view = sd.keys()
    del view[0]
    assert sd == {'b': 2, 'c': 3}


def test_delitem_single_negative_index():
    """Test that del view[-1] removes last item."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    view = sd.keys()
    del view[-1]
    assert sd == {'a': 1, 'b': 2}


def test_delitem_indexerror_positive():
    """Test that IndexError is raised for out-of-range positive index."""
    sd = SortedDict({'a': 1, 'b': 2})
    view = sd.keys()
    with pytest.raises(IndexError):
        del view[2]


def test_delitem_indexerror_negative():
    """Test that IndexError is raised for out-of-range negative index."""
    sd = SortedDict({'a': 1, 'b': 2})
    view = sd.keys()
    with pytest.raises(IndexError):
        del view[-3]


def test_delitem_slice_indexerror():
    """Test that IndexError is raised for out-of-range slice."""
    sd = SortedDict({'a': 1, 'b': 2})
    view = sd.keys()
    with pytest.raises(IndexError):
        del view[1:5]


def test_delitem_slice_empty():
    """Test that del view[1:1] does nothing (empty slice)."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    view = sd.keys()
    del view[1:1]  # Empty slice, should not change anything
    assert sd == {'a': 1, 'b': 2, 'c': 3}


def test_delitem_multiple_operations():
    """Test multiple delitem operations in sequence."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5})
    view = sd.keys()
    del view[0]   # Remove 'a'
    del view[-1]  # Remove 'e'
    del view[1:3] # Remove 'b' and 'c'
    assert sd == {'d': 4, 'e': 5}


def test_delitem_slice_with_step():
    """Test that del view[::2] removes every other item."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5})
    view = sd.keys()
    del view[::2]  # Should remove 'a', 'c', 'e'
    assert sd == {'b': 2, 'd': 4}