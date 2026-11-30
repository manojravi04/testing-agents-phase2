import pytest
from sortedcontainers import SortedList

class TestSortedListBisectRight:

    def test_value_smaller_than_all_elements(self):
        """Test bisect_right when value is smaller than all elements.
        
        Insertion point should be at index 0.
        """
        sl = SortedList([10, 20, 30])
        assert sl.bisect_right(5) == 0

    def test_value_at_right_boundary(self):
        """Test bisect_right when value equals the last element.
        
        Should return index after the last element.
        """
        sl = SortedList([10, 20, 30])
        assert sl.bisect_right(30) == 3

    def test_value_in_list_middle(self):
        """Test bisect_right when value exists in the middle of list.
        
        Should return index after any existing values.
        """
        sl = SortedList([10, 12, 14])
        assert sl.bisect_right(12) == 2

    def test_value_between_elements(self):
        """Test bisect_right when value is between existing elements.
        
        Insertion point should be between the surrounding elements.
        """
        sl = SortedList([10, 20, 30])
        assert sl.bisect_right(15) == 1

    def test_duplicate_values(self):
        """Test bisect_right with multiple duplicate values.
        
        Should return index after all existing values.
        """
        sl = SortedList([10, 10, 10, 20])
        assert sl.bisect_right(10) == 3

    def test_single_element_list(self):
        """Test bisect_right with single element list."""
        sl = SortedList([10])
        assert sl.bisect_right(5) == 0
        assert sl.bisect_right(10) == 1
        assert sl.bisect_right(15) == 1

    def test_negative_values(self):
        """Test bisect_right with negative values."""
        sl = SortedList([-10, -5, 0, 5, 10])
        assert sl.bisect_right(-10) == 1
        assert sl.bisect_right(-7) == 1
        assert sl.bisect_right(-2) == 2
        assert sl.bisect_right(10) == 5
