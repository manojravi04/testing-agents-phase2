"""Tests for SortedList.count method - specifically testing the bug where count returns 0 for values in the list.

Bug Description:
The count() method has an inverted condition on line 1251 that causes it to return 0 
for any value that exists in the list but is not the maximum value in its sublist.

Expected Behavior:
count() should return the number of occurrences of the value in the sorted list.

Current Behavior:
count() returns 0 for values that are not the maximum in their sublist.
"""
from sortedcontainers import SortedList


def test_count_single_sublist_duplicates():
    """Test that count works correctly when all values are in a single sublist."""
    sl = SortedList()
    sl.update([1, 1, 1, 2, 2, 3])
    
    # Bug: count returns 0 for non-max values in single sublist
    assert sl.count(1) == 3, f"Expected 3, got {sl.count(1)}"
    assert sl.count(2) == 2, f"Expected 2, got {sl.count(2)}"
    assert sl.count(3) == 1, f"Expected 1, got {sl.count(3)}"


def test_count_with_multiple_sublists():
    """Test count when values are spread across multiple sublists."""
    sl = SortedList()
    sl._load = 5  # Small load factor to force multiple sublists
    
    # Add values that will split into multiple sublists
    for i in range(20):
        sl.add(i)
    
    # Count should work correctly
    assert sl.count(5) == 1, f"Expected 1, got {sl.count(5)}"
    assert sl.count(10) == 1, f"Expected 1, got {sl.count(10)}"


def test_count_value_not_in_list():
    """Test count for value not in list."""
    sl = SortedList([1, 2, 3])
    assert sl.count(5) == 0


def test_count_all_same_values():
    """Test count when all values are the same."""
    sl = SortedList()
    sl.update([5, 5, 5, 5, 5])
    assert sl.count(5) == 5, f"Expected 5, got {sl.count(5)}"


def test_count_negative_values():
    """Test count with negative values."""
    sl = SortedList()
    sl.update([-5, -5, -3, -3, -1])
    assert sl.count(-5) == 2, f"Expected 2, got {sl.count(-5)}"
    assert sl.count(-3) == 2, f"Expected 2, got {sl.count(-3)}"


def test_count_mixed_range():
    """Test count with a wide range of values."""
    sl = SortedList()
    sl.update(range(100))
    sl.update([50, 50, 50])  # Add duplicates in the middle
    
    assert sl.count(50) == 3, f"Expected 3, got {sl.count(50)}"
    assert sl.count(0) == 1, f"Expected 1, got {sl.count(0)}"
    assert sl.count(99) == 1, f"Expected 1, got {sl.count(99)}"
