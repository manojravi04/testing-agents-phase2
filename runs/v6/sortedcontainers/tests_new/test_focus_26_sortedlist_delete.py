import pytest
from sortedcontainers import SortedList

class TestSortedListDelete:
    """Tests for SortedList._delete through public methods."""

    def test_remove_single_element_small_list(self):
        """Test removing an element from a small list that stays above half load."""
        sl = SortedList([1, 2, 3, 4, 5])
        sl.remove(3)
        assert sl == [1, 2, 4, 5]
        assert len(sl) == 4

    def test_remove_middle_element_maintains_order(self):
        """Test removing middle element maintains sorted order."""
        sl = SortedList([1, 2, 3, 4, 5, 6, 7])
        sl.remove(4)
        assert sl == [1, 2, 3, 5, 6, 7]
        assert len(sl) == 6

    def test_remove_first_element(self):
        """Test removing first element."""
        sl = SortedList([1, 2, 3, 4, 5])
        sl.remove(1)
        assert sl == [2, 3, 4, 5]
        assert len(sl) == 4

    def test_remove_last_element(self):
        """Test removing last element."""
        sl = SortedList([1, 2, 3, 4, 5])
        sl.remove(5)
        assert sl == [1, 2, 3, 4]
        assert len(sl) == 4

    def test_remove_duplicate_elements(self):
        """Test removing one of several identical elements."""
        sl = SortedList([1, 1, 1, 1, 1])
        sl.remove(1)
        assert sl == [1, 1, 1, 1]
        assert len(sl) == 4

    def test_remove_from_large_list(self):
        """Test removing from a large list maintains internal structure."""
        sl = SortedList(range(1000))
        sl.remove(500)
        assert sl[499] == 499
        assert sl[500] == 501
        assert len(sl) == 999

    def test_remove_via_delitem(self):
        """Test removing via __delitem__."""
        sl = SortedList([1, 2, 3, 4, 5])
        del sl[2]
        assert sl == [1, 2, 4, 5]
        assert len(sl) == 4

    def test_remove_via_pop(self):
        """Test removing via pop method."""
        sl = SortedList([1, 2, 3, 4, 5])
        popped = sl.pop(2)
        assert sl == [1, 2, 4, 5]
        assert len(sl) == 4
        assert popped == 3

    def test_remove_via_clear(self):
        """Test removing all via clear method."""
        sl = SortedList([1, 2, 3, 4, 5])
        sl.clear()
        assert sl == []
        assert len(sl) == 0
