import pytest
from sortedcontainers import SortedDict


def test_peekitem_default_returns_last():
    """Test that peekitem() with default index returns last item (docstring says -1)."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.peekitem()
    assert result == ('c', 3), "Default index should return last item"


def test_peekitem_index_0_returns_first():
    """Test that peekitem(0) returns first item."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.peekitem(0)
    assert result == ('a', 1), "Index 0 should return first item"


def test_peekitem_index_minus_1_returns_last():
    """Test that peekitem(-1) returns last item."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.peekitem(-1)
    assert result == ('c', 3), "Index -1 should return last item"


def test_peekitem_index_1_returns_second():
    """Test that peekitem(1) returns second item."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.peekitem(1)
    assert result == ('b', 2), "Index 1 should return second item"


def test_peekitem_index_minus_2_returns_second_last():
    """Test that peekitem(-2) returns second last item."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.peekitem(-2)
    assert result == ('b', 2), "Index -2 should return second last item"


def test_peekitem_empty_dict_raises_indexerror():
    """Test that peekitem on empty dict raises IndexError."""
    sd = SortedDict()
    with pytest.raises(IndexError):
        sd.peekitem()


def test_peekitem_index_out_of_range_positive():
    """Test that peekitem with index past end raises IndexError."""
    sd = SortedDict({'a': 1})
    with pytest.raises(IndexError):
        sd.peekitem(100)


def test_peekitem_index_out_of_range_negative():
    """Test that peekitem with negative index out of range raises IndexError."""
    sd = SortedDict({'a': 1})
    with pytest.raises(IndexError):
        sd.peekitem(-2)


def test_peekitem_does_not_modify_dict():
    """Test that peekitem does not modify the sorted dict."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    sd.peekitem()
    sd.peekitem(0)
    sd.peekitem(-1)
    assert len(sd) == 3, "Dict length should not change"
    assert list(sd) == ['a', 'b', 'c'], "Dict order should not change"


def test_peekitem_single_item():
    """Test peekitem on dict with single item."""
    sd = SortedDict({'x': 10})
    result = sd.peekitem()
    assert result == ('x', 10), "Single item should be returned"
    result = sd.peekitem(0)
    assert result == ('x', 10), "Index 0 on single item should work"
    with pytest.raises(IndexError):
        sd.peekitem(1)
    with pytest.raises(IndexError):
        sd.peekitem(-2)


def test_peekitem_two_items():
    """Test peekitem on dict with two items."""
    sd = SortedDict({'a': 1, 'b': 2})
    result = sd.peekitem()
    assert result == ('b', 2), "Default should return last (b, 2)"
    result = sd.peekitem(0)
    assert result == ('a', 1), "Index 0 should return first (a, 1)"
    result = sd.peekitem(-1)
    assert result == ('b', 2), "Index -1 should return last (b, 2)"
    result = sd.peekitem(-2)
    assert result == ('a', 1), "Index -2 should return first (a, 1)"