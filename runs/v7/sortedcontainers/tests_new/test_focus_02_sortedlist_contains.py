"""Tests for SortedList.__contains__ focusing on unchecked lines."""
import pytest
from sortedcontainers import SortedList

class TestSortedListContainsEmpty:
    """Test __contains__ with empty sorted list."""

    def test_empty_list_contains_returns_false_for_various_types(self):
        """Empty list should not contain values of different types."""
        sl = SortedList()
        assert 1 not in sl
        assert 1.5 not in sl
        assert 'a' not in sl
        assert None not in sl
        assert [] not in sl

class TestSortedListContainsExistingValues:
    """Test __contains__ with existing values."""

    def test_contains_first_element(self):
        """List should contain its first element."""
        sl = SortedList([1, 2, 3])
        assert 1 in sl

    def test_contains_last_element(self):
        """List should contain its last element."""
        sl = SortedList([1, 2, 3])
        assert 3 in sl

    def test_contains_middle_element(self):
        """List should contain middle elements."""
        sl = SortedList([1, 2, 3, 4, 5])
        assert 2 in sl
        assert 4 in sl

    def test_contains_single_element_list(self):
        """List with one element should contain that element."""
        sl = SortedList([42])
        assert 42 in sl

    def test_contains_value_added_later(self):
        """List should contain value added after initialization."""
        sl = SortedList([1, 2])
        sl.add(3)
        assert 3 in sl

    def test_contains_value_added_via_update(self):
        """List should contain value added via update."""
        sl = SortedList([1, 2])
        sl.update([3, 4])
        assert 3 in sl
        assert 4 in sl

class TestSortedListContainsNonExistingValues:
    """Test __contains__ with non-existing values."""

    def test_not_contains_value_before_first(self):
        """List should not contain value before first element."""
        sl = SortedList([1, 2, 3])
        assert 0 not in sl

    def test_not_contains_value_after_last(self):
        """List should not contain value after last element."""
        sl = SortedList([1, 2, 3])
        assert 4 not in sl

    def test_not_contains_value_between_elements(self):
        """List should not contain value between elements."""
        sl = SortedList([1, 3, 5])
        assert 2 not in sl
        assert 4 not in sl

    def test_not_contains_value_after_remove(self):
        """List should not contain value after remove."""
        sl = SortedList([1, 2, 3])
        sl.remove(2)
        assert 2 not in sl
        assert 1 in sl
        assert 3 in sl

    def test_not_contains_value_after_clear(self):
        """List should not contain any value after clear."""
        sl = SortedList([1, 2, 3])
        sl.clear()
        assert 1 not in sl
        assert 2 not in sl
        assert 3 not in sl
        assert 0 not in sl
        assert 100 not in sl

class TestSortedListContainsEdgeCases:
    """Test __contains__ with edge case values."""

    def test_contains_zero(self):
        """List should contain zero if added."""
        sl = SortedList()
        sl.add(0)
        assert 0 in sl

    def test_not_contains_zero_when_not_added(self):
        """List should not contain zero if not added."""
        sl = SortedList([-1, 1])
        assert 0 not in sl

    def test_contains_negative_value(self):
        """List should contain negative value if added."""
        sl = SortedList()
        sl.add(-5)
        assert -5 in sl

    def test_not_contains_negative_value_when_not_added(self):
        """List should not contain negative value if not added."""
        sl = SortedList([-1, -2])
        assert -5 not in sl

    def test_contains_float_value(self):
        """List should contain float value if added."""
        sl = SortedList()
        sl.add(3.14)
        assert 3.14 in sl

    def test_not_contains_float_value_when_not_added(self):
        """List should not contain float value if not added."""
        sl = SortedList([3.0, 3.2])
        assert 3.14 not in sl

    def test_contains_string_value(self):
        """List should contain string value if added."""
        sl = SortedList()
        sl.add('hello')
        assert 'hello' in sl

    def test_not_contains_string_value_when_not_added(self):
        """List should not contain string value if not added."""
        sl = SortedList(['a', 'b', 'c'])
        assert 'd' not in sl

    def test_contains_value_after_multiple_adds(self):
        """List should contain value after multiple adds."""
        sl = SortedList()
        sl.add(1)
        sl.add(2)
        sl.add(3)
        assert 2 in sl

    def test_contains_value_in_sorted_order(self):
        """List should contain values regardless of insertion order."""
        sl = SortedList()
        sl.add(5)
        sl.add(1)
        sl.add(3)
        assert 3 in sl

class TestSortedListContainsWithDuplicates:
    """Test __contains__ with duplicate values."""

    def test_contains_duplicate_value(self):
        """List should contain value even if added multiple times."""
        sl = SortedList()
        sl.add(5)
        sl.add(5)
        sl.add(5)
        assert 5 in sl

    def test_contains_duplicate_value_after_update(self):
        """List should contain value added via update with duplicates."""
        sl = SortedList()
        sl.update([1, 2, 2, 3])
        assert 2 in sl

class TestSortedListContainsAfterOperations:
    """Test __contains__ after various operations."""

    def test_contains_after_pop(self):
        """List should not contain value after pop."""
        sl = SortedList([1, 2, 3])
        sl.pop()
        assert 3 not in sl
        assert 1 in sl
        assert 2 in sl

    def test_contains_after_index_access(self):
        """List should still contain values after index access."""
        sl = SortedList([1, 2, 3])
        _ = sl[0]
        assert 1 in sl
        assert 2 in sl
        assert 3 in sl

    def test_contains_after_slice_access(self):
        """List should still contain values after slice access."""
        sl = SortedList([1, 2, 3, 4, 5])
        _ = sl[1:3]
        assert 1 in sl
        assert 2 in sl
        assert 3 in sl
        assert 4 in sl
        assert 5 in sl
