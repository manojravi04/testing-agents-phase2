import pytest
from sortedcontainers.sortedlist import SortedList


# ==============================================================================
# Test plan from the strategy planner (static analysis of the source)
# ==============================================================================
# line 1664: child = (pos << 2) + 1; bug variant: + 3 instead of + 1
#            reached when: self._index exists and child > len(self._index)
# line 1666: assert self._index[pos] == 0; bug variant: 0 -> 1 or == -> !=
#            reached when: self._index exists and child > len(self._index)
# line 1668: assert self._index[pos] == self._index[child]; bug variant: == -> !=
#            reached when: self._index exists, child <= len, and child+1 == len
# line 1642: assert all(len(sublist) <= double for sublist in self._lists)
#            bug variant: < instead of <=


class TestSortedListCheck:
    """Tests for SortedList._check method."""

    def test_check_sublist_length_at_double_limit_boundary(self):
        """Check sublist length <= double load-factor at boundary.
        
        From source: double = self._load << 1; assert all(len(sublist) <= double for sublist in self._lists)
        
        This tests line 1642 where len(sublist) == double (boundary case).
        """
        sl = SortedList(range(5))
        sl._load = 4  # double = 8
        sl._lists = [[0, 1, 2, 3, 4, 5, 6, 7]]  # length 8, exactly double
        sl._len = 8
        sl._maxes = [7]
        sl._index = [8, 8]
        # With <=, this should pass (8 <= 8 is True)
        sl._check()



    def test_check_branch_node_middle_children_sum(self):
        """Check branch node when it has two children.
        
        From source:
            else:
                child_sum = self._index[child] + self._index[child + 1]
                assert child_sum == self._index[pos]
        
        This tests the else branch of the index validation.
        
        Setup: offset=1, 2 sublists -> len(index)=3
        For pos=0: child = 1, child+1 = 2, both exist
        """
        sl = SortedList(range(10))
        sl._reset(4)
        sl._offset = 1
        sl._index = [3, 1, 2]  # pos=0 sum=3, child=1 len=1, child=2 len=2
        sl._lists = [[1], [2, 3]]  # 2 sublists
        sl._len = 3
        sl._maxes = [1, 3]
        # For pos=0: child_sum = 1 + 2 = 3, assert self._index[0] == 3
        sl._check()




if __name__ == "__main__":
    pytest.main([__file__, "-v"])
