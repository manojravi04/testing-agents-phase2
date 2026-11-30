import pytest
from sortedcontainers import SortedDict

def test_peekitem_two_items_index_0():
    """Test peekitem with two items, index=0 returns first."""
    sd = SortedDict({'a': 1, 'b': 2})
    result = sd.peekitem(0)
    assert result == ('a', 1)

def test_peekitem_two_items_index_minus2():
    """Test peekitem with two items, index=-2 returns first (second-to-last)."""
    sd = SortedDict({'a': 1, 'b': 2})
    result = sd.peekitem(-2)
    assert result == ('a', 1)

def test_peekitem_four_items_various_indices():
    """Test peekitem with four items at various indices."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3, 'd': 4})
    assert sd.peekitem(0) == ('a', 1)
    assert sd.peekitem(1) == ('b', 2)
    assert sd.peekitem(2) == ('c', 3)
    assert sd.peekitem(3) == ('d', 4)
    assert sd.peekitem(-1) == ('d', 4)
    assert sd.peekitem(-2) == ('c', 3)
    assert sd.peekitem(-3) == ('b', 2)
    assert sd.peekitem(-4) == ('a', 1)

def test_peekitem_boundary_index_minus_len():
    """Test peekitem at index exactly at the boundary (first item)."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.peekitem(-3)
    assert result == ('a', 1)

def test_peekitem_boundary_index_len_minus_1():
    """Test peekitem at index exactly at the boundary (last item)."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.peekitem(2)
    assert result == ('c', 3)

def test_peekitem_three_items_edge_cases():
    """Test peekitem with three items at all valid indices."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    assert sd.peekitem(0) == ('a', 1)
    assert sd.peekitem(1) == ('b', 2)
    assert sd.peekitem(2) == ('c', 3)
    assert sd.peekitem(-1) == ('c', 3)
    assert sd.peekitem(-2) == ('b', 2)
    assert sd.peekitem(-3) == ('a', 1)

def test_peekitem_large_index_raises():
    """Test that very large positive index raises IndexError."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    with pytest.raises(IndexError):
        sd.peekitem(100)
    with pytest.raises(IndexError):
        sd.peekitem(1000)

def test_peekitem_large_negative_index_raises():
    """Test that very large negative index raises IndexError."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    with pytest.raises(IndexError):
        sd.peekitem(-100)
    with pytest.raises(IndexError):
        sd.peekitem(-1000)
