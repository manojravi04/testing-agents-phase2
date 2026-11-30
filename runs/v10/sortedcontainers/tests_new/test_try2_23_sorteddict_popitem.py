from sortedcontainers import SortedDict
import pytest

def test_popitem_index_2_returns_third():
    """Test index=2: should return third item in sorted order."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3, 'd': 4})
    result = sd.popitem(2)
    assert result == ('c', 3)
    assert list(sd) == ['a', 'b', 'd']
    assert len(sd) == 3

def test_popitem_index_minus_2():
    """Test index=-2: should return second to last item in sorted order."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3, 'd': 4})
    result = sd.popitem(-2)
    assert result == ('c', 3)
    assert list(sd) == ['a', 'b', 'd']
    assert len(sd) == 3

def test_popitem_index_minus_3():
    """Test index=-3: should return third to last item in sorted order."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5})
    result = sd.popitem(-3)
    assert result == ('c', 3)
    assert list(sd) == ['a', 'b', 'd', 'e']
    assert len(sd) == 4

def test_popitem_index_0_after_setdefault():
    """Test index=0 after setdefault operation."""
    sd = SortedDict({'b': 2, 'c': 3})
    sd.setdefault('a', 1)
    result = sd.popitem(0)
    assert result == ('a', 1)
    assert list(sd) == ['b', 'c']
    assert len(sd) == 2

def test_popitem_index_boundary_values():
    """Test popitem with index values at and near boundaries."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    result = sd.popitem(0)
    assert result == ('a', 1)
    result = sd.popitem(1)
    assert result == ('c', 3)
    result = sd.popitem(0)
    assert result == ('b', 2)
    assert len(sd) == 0
