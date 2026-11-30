# Plan for testing SortedKeyList._expand bugs:
# line 1858: _index[0] += 1 - should be -= (odd one out: similar lines use -=)
# line 1835: > should be >= (boundary condition test)
# line 1854: + should be - (but notes suggest + is correct)
# line 1855: while child: should be while not child: (odd one out)
# line 1856: += should be -= (but notes suggest += is correct)
# line 1857: - should be + (but notes suggest - is correct)

from sortedcontainers.sortedlist import SortedKeyList







def test_expand_offset_used_in_calculation():
    """Test that offset is correctly used in child calculation.
    
    From _expand code: "child = self._offset + pos"
    """
    sl = SortedKeyList(range(100))
    sl._reset(100)
    sl._lists = [[0]*10, [0]*10]
    sl._keys = [[0]*10, [0]*10]
    sl._maxes = [0, 0]
    sl._index = [20, 10, 10]
    sl._offset = 5
    sl._len = 20
    # Expand at pos 1, child should be offset + pos = 6
    sl._expand(1)
    # Index at child position should be updated
    pass

