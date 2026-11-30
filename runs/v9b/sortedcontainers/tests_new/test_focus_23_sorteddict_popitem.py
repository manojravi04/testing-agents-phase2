import pytest
from sortedcontainers import SortedDict

def test_popitem_default_returns_last():
    """Test default behavior - should return last item (index=-1)."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.popitem()
    assert result == ('c', 3)
    assert len(sd) == 2
    assert 'c' not in sd

def test_popitem_index_0_returns_first():
    """Test index=0 returns first item in sorted order."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.popitem(0)
    assert result == ('a', 1)
    assert len(sd) == 2
    assert 'a' not in sd

def test_popitem_index_1_returns_second():
    """Test index=1 returns second item in sorted order."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.popitem(1)
    assert result == ('b', 2)
    assert len(sd) == 2
    assert 'b' not in sd

def test_popitem_empty_raises_keyerror():
    """Test empty dict raises KeyError as documented."""
    sd = SortedDict()
    with pytest.raises(KeyError, match='dictionary is empty'):
        sd.popitem()

def test_popitem_out_of_range_raises_indexerror():
    """Test out of range index raises IndexError as documented."""
    sd = SortedDict({'a': 1, 'b': 2})
    with pytest.raises(IndexError, match='list index out of range'):
        sd.popitem(100)

def test_popitem_negative_index_out_of_range():
    """Test negative index out of range raises IndexError."""
    sd = SortedDict({'a': 1, 'b': 2})
    with pytest.raises(IndexError, match='list index out of range'):
        sd.popitem(-100)

def test_popitem_multiple_calls_state():
    """Test multiple popitem calls correctly modify state."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3, 'd': 4})
    result1 = sd.popitem()
    assert result1 == ('d', 4)
    result2 = sd.popitem(0)
    assert result2 == ('a', 1)
    assert len(sd) == 2
    assert 'b' in sd
    assert 'c' in sd
    assert sd['b'] == 2
    assert sd['c'] == 3

def test_popitem_single_item():
    """Test popitem on single item dict."""
    sd = SortedDict({'x': 10})
    result = sd.popitem()
    assert result == ('x', 10)
    assert len(sd) == 0
