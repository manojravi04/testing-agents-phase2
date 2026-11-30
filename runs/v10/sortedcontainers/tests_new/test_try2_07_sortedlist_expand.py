"""Tests for SortedList._expand focusing on unchecked lines.

Unchecked lines:
- line 302: `if len(_lists[pos]) > (_load << 1):` - changing 1 -> 2 is not detected
- line 316: `child = self._offset + pos` - changing + -> - is not detected
- line 317: `while child:` - changing True -> False is not detected  
- line 318: `_index[child] += 1` - changing += -> -= or 1 -> 2 is not detected

These tests exercise the expansion logic through public methods that trigger _expand.
"""
from sortedcontainers import SortedList

def test_expand_then_pop_maintains_structure():
    """Test that expansion followed by pop maintains correct state.
    
    After expansion, the index structure should remain valid after pop operations.
    """
    sl = SortedList()
    for i in range(12):
        sl.add(i)
    assert len(sl) == 12
    assert list(sl) == list(range(12))
    sl.pop()
    sl.pop()
    assert len(sl) == 10
    assert list(sl) == list(range(10))

def test_expand_with_bisect_operations():
    """Test expansion with bisect_left and bisect_right operations.
    
    These methods depend on the internal structure being correct after expansion.
    """
    sl = SortedList()
    for i in range(10):
        sl.add(i)
    left_idx = sl.bisect_left(5)
    assert left_idx == 5
    right_idx = sl.bisect_right(5)
    assert right_idx == 6
    assert sl[left_idx] == 5
    assert sl[right_idx] == 6

def test_expand_then_index_operations():
    """Test expansion followed by index() operations.
    
    The index method depends on the internal structure being correct.
    """
    sl = SortedList()
    for i in range(12):
        sl.add(i)
    idx = sl.index(5)
    assert idx == 5
    idx = sl.index(5, 0, 10)
    assert idx == 5
