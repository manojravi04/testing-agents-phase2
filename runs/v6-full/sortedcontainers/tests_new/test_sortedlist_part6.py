"""Tests for SortedList bugs in sortedcontainers/sortedlist.py.

Bugs to detect:
- line 1632: assert self._lists[pos - 1][-1] <= self._lists[pos][0]
  Bug: - should be + (comparing wrong sublists)
- line 1664: child = (pos << 2) + 1
  Bug: 2 should be 1 (wrong child calculation - should be pos*2+1)
- line 1666: assert self._index[pos] == 0
  Bug: 0 should be 1 (wrong expected value)
- line 1668: assert self._index[pos] == self._index[child]
  Bug: == should be != (wrong comparison)
"""

import pytest
from sortedcontainers.sortedlist import SortedList




def test_count_after_mul():
    """count() should return correct count after multiplication."""
    sl = SortedList(['a', 'b', 'c'])
    sl *= 3
    assert sl.count('a') == 3








































































def test_count_multiple_values():
    """count() should return correct count for multiple values."""
    sl = SortedList([1, 1, 2, 2, 2, 3, 3])
    assert sl.count(1) == 2
    assert sl.count(2) == 3
    assert sl.count(3) == 2




def test_count_after_remove():
    """count() should decrease correctly after remove."""
    sl = SortedList([1, 1, 1, 2, 2, 3])
    sl.remove(1)
    assert sl.count(1) == 2
