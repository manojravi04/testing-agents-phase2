"""Tests for SortedKeyList.irange_key to detect bugs."""
import pytest
from sortedcontainers.sortedlist import SortedKeyList


class TestIrangleKeyMaxBoundary:
    """Test irange_key with max_key at various boundaries."""

    def test_irange_key_max_key_exceeds_all_with_inclusive_false(self):
        """
        Test irange_key when max_key exceeds all values and inclusive[1] is False.
        When max_key is greater than all keys and inclusive is False, the range
        should be empty (no elements below max_key).
        
        This test detects the bug where max_pos += 1 causes an IndexError.
        """
        slt = SortedKeyList([1, 2, 3, 4, 5])
        result = list(slt.irange_key(max_key=100, inclusive=(False, False)))
        assert result == []











    def test_irange_key_min_max_both_exceeding_with_inclusive_true(self):
        """
        Test irange_key when both min_key and max_key exceed all values and
        inclusive is (True, True). The range should include all elements.
        """
        slt = SortedKeyList([1, 2, 3, 4, 5])
        result = list(slt.irange_key(min_key=100, max_key=200, inclusive=(True, True)))
        assert result == [1, 2, 3, 4, 5]


class TestIrangleKeyWithKeyFunction:
    """Test irange_key with a key function."""

    def test_irange_key_with_modulo_key_exceeds_max(self):
        """
        Test irange_key with a modulo key function when max_key exceeds all.
        When using a key function, max_key exceeding all values with inclusive=False
        should return an empty range.
        """
        slt = SortedKeyList(range(10), key=lambda x: x % 10)
        result = list(slt.irange_key(max_key=100, inclusive=(False, False)))
        assert result == []

    def test_irange_key_with_neg_key_exceeds_max(self):
        """
        Test irange_key with a negation key function when max_key exceeds all.
        When using negation key, max_key exceeding all values with inclusive=False
        should return an empty range.
        """
        slt = SortedKeyList(range(10), key=lambda x: -x)
        result = list(slt.irange_key(max_key=100, inclusive=(False, False)))
        assert result == []


class TestIrangleKeyEdgeCases:
    """Test irange_key with edge cases."""


    def test_irange_key_single_element(self):
        """
        Test irange_key on a single-element SortedKeyList.
        When max_key exceeds the single element with inclusive=False, result should be empty.
        """
        slt = SortedKeyList([5])
        result = list(slt.irange_key(max_key=100, inclusive=(False, False)))
        assert result == []



