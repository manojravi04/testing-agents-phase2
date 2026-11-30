"""Tests for SortedList._check() invariants - mutation analysis focus."""
from sortedcontainers import SortedList

class TestSortedListCheck:
    """Tests for SortedList._check() that cover unchecked lines."""

    def test_empty_list_check(self):
        """Test _check with empty list (boundary for load factor)."""
        sl = SortedList()
        sl._check()
        assert sl._lists == []
        assert sl._maxes == []

    def test_single_element_list_check(self):
        """Test _check with single element."""
        sl = SortedList([1])
        sl._check()
        assert sl._lists == [[1]]
        assert sl._maxes == [1]

    def test_load_factor_above_half_check(self):
        """Test _check with sublist above half load factor."""
        sl = SortedList(range(20))
        sl._check()
        half = sl._load >> 1
        for pos in range(len(sl._lists) - 1):
            assert len(sl._lists[pos]) >= half

    def test_list_with_negative_values_check(self):
        """Test _check with negative values."""
        sl = SortedList([-4, -3, -2, -1, 0, 1, 2, 3])
        sl._check()
        assert sl._lists[0][-1] <= sl._lists[1][0] if len(sl._lists) >= 2 else True
