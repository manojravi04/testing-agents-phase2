import pytest
from sortedcontainers import SortedDict

def test_peekitem_index_0_returns_first():
    """Test that index=0 returns first item in sorted order."""
    sd = SortedDict({'c': 3, 'a': 1, 'b': 2})
    result = sd.peekitem(0)
    assert result == ('a', 1)

def test_peekitem_index_1_returns_second():
    """Test that index=1 returns second item in sorted order."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.peekitem(1)
    assert result == ('b', 2)

def test_peekitem_negative_index():
    """Test negative indices work as expected."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3, 'd': 4})
    result = sd.peekitem(-1)
    assert result == ('d', 4)
    result = sd.peekitem(-2)
    assert result == ('c', 3)

def test_peekitem_empty_dict_raises():
    """Test that empty dict raises IndexError for any index."""
    sd = SortedDict()
    with pytest.raises(IndexError):
        sd.peekitem()
    with pytest.raises(IndexError):
        sd.peekitem(0)
    with pytest.raises(IndexError):
        sd.peekitem(-1)

def test_peekitem_does_not_modify_dict():
    """Test that peekitem does not modify the sorted dict."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    sd.peekitem()
    sd.peekitem(0)
    sd.peekitem(-1)
    assert len(sd) == 3
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3

def test_peekitem_out_of_range_positive():
    """Test positive index out of range raises IndexError."""
    sd = SortedDict({'a': 1, 'b': 2})
    with pytest.raises(IndexError):
        sd.peekitem(2)
    with pytest.raises(IndexError):
        sd.peekitem(100)

def test_peekitem_out_of_range_negative():
    """Test negative index out of range raises IndexError."""
    sd = SortedDict({'a': 1, 'b': 2})
    with pytest.raises(IndexError):
        sd.peekitem(-3)
    with pytest.raises(IndexError):
        sd.peekitem(-100)

def test_peekitem_index_2():
    """Test index=2 returns third item in sorted order."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.peekitem(2)
    assert result == ('c', 3)
