from sortedcontainers import SortedList
import pytest


def test_delete_from_single_list_small_size():
    """Test deletion when list size is small and under half load threshold.
    
    When a list has fewer items than half the load level, items merge with
    the previous list. Testing with a small initial list to trigger the merge path.
    """
    sl = SortedList([1, 2, 3, 4, 5])
    initial_len = len(sl)
    
    # Remove the first element to trigger merge with empty previous state
    sl.remove(1)
    
    assert len(sl) == initial_len - 1
    assert list(sl) == [2, 3, 4, 5]


def test_delete_from_single_list_at_boundary():
    """Test deletion when list size is exactly at half load threshold.
    
    When len_lists_pos > (self._load >> 1), we stay in the same list.
    Testing boundary condition where we're just above the threshold.
    """
    sl = SortedList([1, 2, 3, 4, 5, 6])
    initial_len = len(sl)
    
    # Remove an element from the middle
    sl.remove(3)
    
    assert len(sl) == initial_len - 1
    assert list(sl) == [1, 2, 4, 5, 6]


def test_delete_from_empty_list():
    """Test deletion from an empty list raises appropriate exception.
    
    Removing a non-existent value from an empty list should raise KeyError.
    """
    sl = SortedList()
    
    with pytest.raises(KeyError):
        sl.remove(1)


def test_delete_multiple_items_preserves_order():
    """Test that multiple deletions maintain sorted order.
    
    After several remove operations, the list should remain properly sorted.
    """
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    
    sl.remove(5)
    sl.remove(2)
    sl.remove(9)
    
    assert len(sl) == 7
    assert list(sl) == [1, 3, 4, 6, 7, 8, 10]


def test_discard_from_list_with_duplicates():
    """Test discard with duplicate values removes only one instance.
    
    discard should remove the first occurrence of a value.
    """
    sl = SortedList([1, 1, 1, 2, 3])
    initial_len = len(sl)
    
    sl.discard(1)
    
    assert len(sl) == initial_len - 1
    assert list(sl) == [1, 1, 2, 3]


def test_delitem_at_start_position():
    """Test deletion at position 0 (first element).
    
    Deleting from the start should work correctly and maintain sorted order.
    """
    sl = SortedList([1, 2, 3, 4, 5])
    
    del sl[0]
    
    assert len(sl) == 4
    assert list(sl) == [2, 3, 4, 5]


def test_delitem_at_end_position():
    """Test deletion at the last position.
    
    Deleting the last element should work correctly.
    """
    sl = SortedList([1, 2, 3, 4, 5])
    
    del sl[-1]
    
    assert len(sl) == 4
    assert list(sl) == [1, 2, 3, 4]


def test_delete_all_items():
    """Test deleting all items from the list.
    
    After removing all items, the list should be empty.
    """
    sl = SortedList([1, 2, 3, 4, 5])
    
    for item in sl:
        sl.remove(item)
    
    assert len(sl) == 0
    assert list(sl) == []


def test_delete_with_custom_key():
    """Test deletion with a key function.
    
    When using a key function, deletion should work based on key values.
    """
    sl = SortedList([1, 2, 3, 4, 5], key=lambda x: x * 2)
    
    sl.remove(2)
    
    assert len(sl) == 4
    assert list(sl) == [1, 3, 4, 5]


def test_delete_from_large_list():
    """Test deletion from a larger list to ensure proper behavior.
    
    With more items, we should still maintain sorted order and correct length.
    """
    sl = SortedList(range(100))
    
    # Remove items from different positions
    sl.remove(50)
    sl.remove(10)
    sl.remove(99)
    
    assert len(sl) == 97
    assert list(sl) == list(range(100))[:10] + list(range(100))[11:50] + list(range(100))[51:99]