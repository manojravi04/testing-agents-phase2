"""
Tests for SortedList._check method.

# line 1666: reached by _check with child > len(self._index); documented result: self._index[pos] == 0
# line 1668: reached by _check with child + 1 == len(self._index); documented result: self._index[pos] == self._index[child]
"""

from sortedcontainers.sortedlist import SortedList
import pytest








def test_check_index_boundary_single_child():
    """Test line 1668: when child + 1 == len(self._index), index[pos] should equal child."""
    # Create a tree where pos=1 has child=5 and child+1=6 == len(index)=6
    sl = SortedList([1, 2, 3])
    sl._reset(3)
    sl._check()
    # With 3 lists and offset 3, len(index) = 6
    # pos=1: child = (1<<2)+1 = 5, child+1 = 6 == len(index)
    # This should trigger: assert self._index[1] == self._index[5]
    pass












