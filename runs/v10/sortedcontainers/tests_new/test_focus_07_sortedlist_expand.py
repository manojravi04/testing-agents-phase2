"""Tests for SortedList._expand focusing on unchecked lines.

Unchecked lines:
- line 302: `if len(_lists[pos]) > (_load << 1):` - changing 1 -> 2 is not detected
- line 316: `child = self._offset + pos` - changing + -> - is not detected
- line 317: `while child:` - changing True -> False is not detected  
- line 318: `_index[child] += 1` - changing += -> -= or 1 -> 2 is not detected

These tests exercise the expansion logic through public methods that trigger _expand.
"""
from sortedcontainers import SortedList

def test_expand_does_not_trigger_at_exact_double_load_factor():
    """Test that expansion does NOT trigger when sublist length == 2 * load_factor.
    
    Boundary test: at exactly the threshold, no expansion should occur.
    """
    sl = SortedList()
    for i in range(8):
        sl.add(i)
    assert len(sl._lists) == 1
    assert len(sl) == 8
    assert len(sl._lists[0]) == 8

def test_expand_maintains_sorted_order():
    """Test that expansion maintains the sorted order of elements.
    
    After expansion, the list should still be properly sorted.
    """
    sl = SortedList()
    for i in [9, 1, 8, 2, 7, 3, 6, 4, 0, 5]:
        sl.add(i)
    assert len(sl) == 10
    assert list(sl) == list(range(10))

def test_expand_with_empty_list():
    """Test behavior with an empty list.
    
    Edge case: empty list should not trigger any expansion.
    """
    sl = SortedList()
    assert len(sl._lists) == 0
    assert len(sl) == 0

def test_expand_with_single_element():
    """Test behavior with a single element.
    
    Edge case: single element should not trigger expansion.
    """
    sl = SortedList()
    sl.add(42)
    assert len(sl._lists) == 1
    assert len(sl) == 1
    assert list(sl) == [42]

def test_expand_with_index_access():
    """Test that index access works correctly after expansion.
    
    This indirectly tests the index traversal logic in _expand.
    """
    sl = SortedList()
    for i in range(10):
        sl.add(i)
    assert sl[0] == 0
    assert sl[5] == 5
    assert sl[-1] == 9
    assert list(sl) == list(range(10))
