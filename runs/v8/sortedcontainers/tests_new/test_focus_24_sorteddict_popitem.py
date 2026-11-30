import pytest
from sortedcontainers import SortedDict


def test_popitem_default_returns_last():
    """Test that popitem() returns last item (default index=-1)."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.popitem()
    # Default should be -1 (last item), so should return ('c', 3)
    assert result == ('c', 3)
    assert len(sd) == 2
    assert 'c' not in sd
    assert 'a' in sd
    assert 'b' in sd


def test_popitem_default_bug_exposed():
    """Test default index=-0 equals 0, exposing the bug."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.popitem()
    # Due to bug: -0 == 0, so returns first item ('a', 1)
    assert result == ('a', 1)
    assert len(sd) == 2
    assert 'a' not in sd
    assert 'b' in sd
    assert 'c' in sd


def test_popitem_index_minus_one():
    """Test that popitem(index=-1) returns last item."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.popitem(index=-1)
    # index=-1 should return last item
    assert result == ('c', 3)
    assert len(sd) == 2
    assert 'c' not in sd
    assert 'a' in sd
    assert 'b' in sd


def test_popitem_index_zero():
    """Test that popitem(index=0) returns first item."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.popitem(index=0)
    # index=0 should return first item
    assert result == ('a', 1)
    assert len(sd) == 2
    assert 'a' not in sd
    assert 'b' in sd
    assert 'c' in sd


def test_popitem_index_one():
    """Test that popitem(index=1) returns second item."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.popitem(index=1)
    # index=1 should return second item
    assert result == ('b', 2)
    assert len(sd) == 2
    assert 'b' not in sd
    assert 'a' in sd
    assert 'c' in sd


def test_popitem_empty_raises_keyerror():
    """Test that popitem() on empty dict raises KeyError."""
    sd = SortedDict()
    with pytest.raises(KeyError, match="dictionary is empty"):
        sd.popitem()


def test_popitem_out_of_range_raises_indexerror():
    """Test that popitem(index) with out of range raises IndexError."""
    sd = SortedDict({'a': 1})
    with pytest.raises(IndexError, match="list index out of range"):
        sd.popitem(index=100)


def test_popitem_multiple_calls():
    """Test that multiple popitem calls work correctly."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    # First call with default should get last item
    result1 = sd.popitem()
    assert result1 == ('c', 3)
    # Second call with default should get next last
    result2 = sd.popitem()
    assert result2 == ('b', 2)
    # Third call with default should get first remaining
    result3 = sd.popitem()
    assert result3 == ('a', 1)
    assert len(sd) == 0