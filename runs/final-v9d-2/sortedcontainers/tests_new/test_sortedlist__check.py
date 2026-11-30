"""Tests for SortedList._check method.

Test plan from static analysis:
- line 1631: for pos in range(1, len(self._lists)): - test boundary where len(self._lists) == 1
- line 1626: for pos in range(1, len(sublist)): - test boundary where len(sublist) == 1
- line 1666: assert self._index[pos] == 0 - test when child > len(self._index)
- line 1642: assert all(len(sublist) <= double for sublist in self._lists) - test at double boundary
- line 1668: assert self._index[pos] == self._index[child] - test when child + 1 == len(self._index)
- line 1664: child = (pos << 2) + 1 - test when pos is at boundary
"""
import pytest
from sortedcontainers.sortedlist import SortedList, SortedKeyList


class TestSortedListCheck:
    """Tests for SortedList._check invariant checking."""















    def test_check_index_boundary_child_exceeds(self):
        """Test when child > len(self._index) triggers the == 0 check."""
        sl = SortedList(range(10))
        sl._reset(4)
        sl._build_index()
        sl._check()
        assert sl._index[sl._offset - 1] == 0 if sl._offset > 0 else True


