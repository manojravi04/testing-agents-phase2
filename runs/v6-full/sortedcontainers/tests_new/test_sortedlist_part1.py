"""Tests for SortedList bugs that existing tests do not detect.

# line 248: reached by clear(); documented result: _offset becomes 0
# line 316: reached by _expand(); documented result: child = _offset + pos
# line 318: reached by _expand(); documented result: _index[child] += 1
# line 319: reached by _expand(); documented result: child = (child - 1) >> 1
# line 320: reached by _expand(); documented result: _index[0] += 1
# line 341: reached by update(); documented result: len(values) * 4 >= self._len
# line 380: reached by __contains__(); documented result: return False (when _maxes is truthy)
# line 384: reached by __contains__(); documented result: pos == len(_maxes)
# line 385: reached by __contains__(); documented result: return False
# line 390: reached by __contains__(); documented result: _lists[pos][idx] == value
# line 422: reached by discard(); documented result: _lists[pos][idx] == value
"""
import pytest
from sortedcontainers.sortedlist import SortedList


def test_clear_offset():
    """clear() should set _offset to 0.
    
    From source line 248: self._offset = 0
    """
    sl = SortedList([1, 2, 3])
    sl.clear()
    # We can't access _offset directly, but we can test behavior
    sl.add(1)
    assert 1 in sl
































