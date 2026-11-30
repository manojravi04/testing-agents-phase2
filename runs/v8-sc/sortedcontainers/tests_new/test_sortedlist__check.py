"""Tests for SortedList._check method bugs.

# line 1666: reached by _check with index node having no children; documented: self._index[pos] should be 0 (sum of no children)
# line 1668: reached by _check with index node having only left child; documented: self._index[pos] should equal self._index[child] (sum of one child)
"""
import pytest
from sortedcontainers.sortedlist import SortedList


def test_check_index_no_children():
    """Index branch node with no children should have value 0.
    
    When child > len(self._index), the assertion checks self._index[pos] == 0.
    """
    sl = SortedList(range(10))
    sl._reset(4)
    sl._build_index()
    sl._check()


def test_check_index_single_child():
    """Index branch node with only left child should have value equal to child.
    
    When child + 1 == len(self._index), the assertion checks self._index[pos] == self._index[child].
    """
    sl = SortedList(range(10))
    sl._reset(4)
    sl._build_index()
    sl._check()


def test_check_index_two_children():
    """Index branch node with two children should have value equal to sum of children.
    
    When both children exist, the assertion checks self._index[pos] == self._index[child] + self._index[child + 1].
    """
    sl = SortedList(range(100))
    sl._reset(10)
    sl._build_index()
    sl._check()




def test_check_maxes_length_equals_lists_length():
    """Length of _maxes should equal length of _lists.
    
    Documentation states: assert len(self._maxes) == len(self._lists)
    """
    sl = SortedList(range(10))
    sl._reset(4)
    sl._lists = [[1, 2], [3, 4, 5]]
    sl._maxes = [2, 5]
    sl._check()


















def test_check_index_branch_nodes_sum():
    """Index branch nodes should equal sum of their children.
    
    Documentation states: assert child_sum == self._index[pos] where child_sum = self._index[child] + self._index[child + 1]
    """
    sl = SortedList(range(100))
    sl._reset(10)
    sl._build_index()
    sl._check()
