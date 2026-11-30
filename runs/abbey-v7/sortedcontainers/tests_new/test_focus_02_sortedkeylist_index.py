from sortedcontainers import SortedKeyList
from operator import neg
import pytest

def test_stop_boundary_values():
    """Test stop parameter with boundary values."""
    slt = SortedKeyList([1, 2, 3, 4, 5])
    with pytest.raises(ValueError):
        slt.index(3, stop=0)
    idx = slt.index(1, stop=1)
    assert idx == 0
    idx = slt.index(2, stop=2)
    assert idx == 1

def test_value_not_in_list_raises():
    """Test that missing value raises ValueError."""
    slt = SortedKeyList([1, 2, 3, 4, 5])
    with pytest.raises(ValueError) as exc_info:
        slt.index(10)
    assert '10 is not in list' in str(exc_info.value)

def test_start_stop_range_excludes_value():
    """Test that start/stop range can exclude the value."""
    slt = SortedKeyList([1, 2, 3, 4, 5])
    with pytest.raises(ValueError):
        slt.index(3, start=3)

def test_key_function_with_index():
    """Test index with key function as shown in docstring."""
    slt = SortedKeyList([5, 4, 3, 2, 1], key=neg)
    idx = slt.index(2)
    assert idx == 3
    with pytest.raises(ValueError):
        slt.index(0)

def test_start_stop_with_key_function():
    """Test start/stop with key function."""
    slt = SortedKeyList([5, 4, 3, 2, 1], key=neg)
    idx = slt.index(3, start=0, stop=5)
    assert idx == 2
    idx = slt.index(3, start=1, stop=4)
    assert idx == 2
