import pytest
from sortedcontainers import SortedDict


def test_peekitem_default_returns_last():
    """Test that peekitem() without arguments returns the last item.
    
    According to docstring: "Optional argument `index` defaults to -1, the last item"
    """
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.peekitem()
    # Default should be -1, which is the last item 'c'
    assert result == ('c', 3)


def test_peekitem_index_0_returns_first():
    """Test that peekitem(0) returns the first item.
    
    According to docstring: "Specify ``index=0`` for the first item"
    """
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.peekitem(0)
    # index 0 should be the first item 'a'
    assert result == ('a', 1)


def test_peekitem_index_1():
    """Test that peekitem(1) returns the second item."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.peekitem(1)
    # index 1 should be the second item 'b'
    assert result == ('b', 2)


def test_peekitem_index_2():
    """Test that peekitem(2) returns the third item."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.peekitem(2)
    # index 2 should be the third item 'c'
    assert result == ('c', 3)


def test_peekitem_negative_index():
    """Test that negative index -1 returns the last item."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.peekitem(-1)
    # index -1 should be the last item 'c'
    assert result == ('c', 3)


def test_peekitem_index_out_of_range():
    """Test that index out of range raises IndexError.
    
    According to docstring: "If the `index` is out of range, raises :exc:`IndexError`"
    """
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    with pytest.raises(IndexError):
        sd.peekitem(100)


def test_peekitem_empty_dict():
    """Test that peekitem on empty dict raises IndexError."""
    sd = SortedDict()
    with pytest.raises(IndexError):
        sd.peekitem()


def test_peekitem_dict_not_modified():
    """Test that peekitem does not modify the dict.
    
    According to docstring: "Unlike :func:`SortedDict.popitem`, the sorted dict is not modified."
    """
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    sd.peekitem()
    sd.peekitem(0)
    sd.peekitem(-1)
    # Dict should remain unchanged
    assert len(sd) == 3
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3