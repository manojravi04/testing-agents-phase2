# Bug plan:
# line 1248: if not _maxes: - test bisect_right with empty list, expects 0
# line 1249: return 0 - test bisect_right with empty list, expects 0
# line 1260: if pos_right == len(_maxes): - test count at boundary (affected by bug on 1260)
# line 1261: return self._len - self._loc - test count across lists (affected by bug on 1261)
# line 1265: if pos_left == pos_right: - test count in single list (affected by bug on 1265)
# line 1266: return idx_right - idx_left - test count in single list (affected by bug on 1266)
# line 1270: return right - left - test count across lists (affected by bug on 1270)
# line 1352: if index == -1: - test pop with -1 index, expects last element
# line 1359: if 0 <= index < len(_lists[0]): - test pop with index in first list
# line 1360: val = _lists[0][index] - test pop with index in first list
# line 1361: self._delete(0, index) - test pop with index in first list
# line 1415: start -= _len - test index with negative start, expects adjusted start

import pytest
from sortedcontainers.sortedlist import SortedList












































def test_index_with_negative_stop():
    """index with negative stop adjusts correctly"""
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl.index(4, 0, -1) == 3
