from sortedcontainers import SortedDict
import pytest


def test_peekitem_default_returns_last():
    """Test default index returns last item (docstring says -1)."""
    # Create dict with 3 items: 'a', 'b', 'c' in sorted order
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    # Default should return last item ('c', 3)
    result = sd.peekitem()
    assert result == ('c', 3)


def test_peekitem_index_0_first():
    """Test index=0 returns first item."""
    # Create dict with 3 items: 'a', 'b', 'c' in sorted order
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    # index=0 should return first item ('a', 1)
    result = sd.peekitem(0)
    assert result == ('a', 1)


def test_peekitem_index_1_second():
    """Test index=1 returns second item."""
    # Create dict with 3 items: 'a', 'b', 'c' in sorted order
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    # index=1 should return second item ('b', 2)
    result = sd.peekitem(1)
    assert result == ('b', 2)


def test_peekitem_index_2_last():
    """Test index=2 returns last item (3 items total)."""
    # Create dict with 3 items: 'a', 'b', 'c' in sorted order
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    # index=2 should return last item ('c', 3)
    result = sd.peekitem(2)
    assert result == ('c', 3)


def test_peekitem_index_negative_1():
    """Test index=-1 returns last item."""
    # Create dict with 3 items: 'a', 'b', 'c' in sorted order
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    # index=-1 should return last item ('c', 3)
    result = sd.peekitem(-1)
    assert result == ('c', 3)


def test_peekitem_index_negative_2():
    """Test index=-2 returns second to last item."""
    # Create dict with 3 items: 'a', 'b', 'c' in sorted order
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    # index=-2 should return second to last item ('b', 2)
    result = sd.peekitem(-2)
    assert result == ('b', 2)


def test_peekitem_index_out_of_range_positive():
    """Test positive index out of range raises IndexError."""
    # Create dict with 3 items
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    # index=100 is out of range (max valid index is 2)
    with pytest.raises(IndexError):
        sd.peekitem(100)


def test_peekitem_index_out_of_range_negative():
    """Test negative index out of range raises IndexError."""
    # Create dict with 3 items
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    # index=-100 is out of range (min valid index is -3)
    with pytest.raises(IndexError):
        sd.peekitem(-100)


def test_peekitem_empty_dict():
    """Test peekitem on empty dict raises IndexError."""
    # Empty dict has no items
    sd = SortedDict()
    # Any index is out of range
    with pytest.raises(IndexError):
        sd.peekitem()


def test_peekitem_single_item():
    """Test peekitem on single item dict."""
    # Create dict with 1 item
    sd = SortedDict({'a': 1})
    # Default should return the only item ('a', 1)
    result = sd.peekitem()
    assert result == ('a', 1)
    # index=0 should also return the only item
    result = sd.peekitem(0)
    assert result == ('a', 1)
    # index=1 is out of range (max valid index is 0)
    with pytest.raises(IndexError):
        sd.peekitem(1)
    # index=-1 should return the only item
    result = sd.peekitem(-1)
    assert result == ('a', 1)
    # index=-2 is out of range (min valid index is -1)
    with pytest.raises(IndexError):
        sd.peekitem(-2)


def test_peekitem_does_not_modify_dict():
    """Test that peekitem does not modify the sorted dict."""
    # Create dict with 3 items
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    # Store initial length
    initial_len = len(sd)
    # Call peekitem multiple times
    sd.peekitem()
    sd.peekitem(0)
    sd.peekitem(-1)
    # Dict should not be modified
    assert len(sd) == initial_len
    # Keys should still be in sorted order
    assert list(sd.keys()) == ['a', 'b', 'c']
    # Items should be unchanged
    assert sd['a'] == 1
    assert sd['b'] == 2
    assert sd['c'] == 3