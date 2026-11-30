from sortedcontainers import SortedDict
import pytest

def test_popitem_index_0_returns_first():
    """Test index=0: should return first item in sorted order."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.popitem(0)
    assert result == ('a', 1)
    assert list(sd) == ['b', 'c']
    assert len(sd) == 2

def test_popitem_index_1_returns_second():
    """Test index=1: should return second item in sorted order."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.popitem(1)
    assert result == ('b', 2)
    assert list(sd) == ['a', 'c']
    assert len(sd) == 2

def test_popitem_empty_raises_keyerror():
    """Test empty dict raises KeyError (documented behavior)."""
    sd = SortedDict()
    with pytest.raises(KeyError):
        sd.popitem()

def test_popitem_out_of_range_raises_indexerror():
    """Test out of range index raises IndexError (documented behavior)."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    with pytest.raises(IndexError):
        sd.popitem(100)

def test_popitem_negative_index():
    """Test negative index works correctly for sorted dict."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.popitem(-1)
    assert result == ('c', 3)
    assert list(sd) == ['a', 'b']
    result = sd.popitem(-2)
    assert result == ('a', 1)
    assert list(sd) == ['b']

def test_popitem_single_item():
    """Test popitem on single-item dict."""
    sd = SortedDict({'a': 1})
    result = sd.popitem()
    assert result == ('a', 1)
    assert len(sd) == 0
    assert list(sd) == []
