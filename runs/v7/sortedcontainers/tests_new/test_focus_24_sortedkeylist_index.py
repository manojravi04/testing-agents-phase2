from sortedcontainers import SortedKeyList
from operator import neg
import pytest

def test_index_basic():
    """Test basic index lookup with default start/stop."""
    slt = SortedKeyList([1, 2, 3, 4, 5])
    assert slt.index(3) == 2

def test_index_value_not_found():
    """Test ValueError when value not in list."""
    slt = SortedKeyList([1, 2, 3, 4, 5])
    with pytest.raises(ValueError):
        slt.index(10)

def test_index_value_outside_range():
    """Test ValueError when value exists but outside start/stop range."""
    slt = SortedKeyList([1, 2, 3, 4, 5])
    with pytest.raises(ValueError):
        slt.index(1, start=2)

def test_index_value_at_boundary():
    """Test value at exact boundary of start/stop."""
    slt = SortedKeyList([1, 2, 3, 4, 5])
    assert slt.index(1, start=0, stop=1) == 0
    assert slt.index(5, start=3, stop=5) == 4

def test_index_value_just_past_boundary():
    """Test value just past boundary of start/stop."""
    slt = SortedKeyList([1, 2, 3, 4, 5])
    with pytest.raises(ValueError):
        slt.index(2, start=2)
    with pytest.raises(ValueError):
        slt.index(4, stop=3)
