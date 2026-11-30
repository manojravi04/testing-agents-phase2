from sortedcontainers import SortedList


def test_bisect_left_empty_list():
    """Test bisect_left on an empty SortedList.
    
    According to the docstring, bisect_left returns the insertion index.
    For an empty list, the insertion index should be 0 (before any elements).
    """
    sl = SortedList()
    result = sl.bisect_left(42)
    assert result == 0, "Empty list should return 0 as insertion index"


def test_bisect_left_single_element():
    """Test bisect_left with a single element list.
    
    For [10], bisect_left(5) should return 0 (before 10).
    For [10], bisect_left(10) should return 0 (before the existing 10).
    For [10], bisect_left(15) should return 1 (after 10).
    """
    sl = SortedList([10])
    
    # Value less than existing
    assert sl.bisect_left(5) == 0
    
    # Value equal to existing - should be before it
    assert sl.bisect_left(10) == 0
    
    # Value greater than existing
    assert sl.bisect_left(15) == 1


def test_bisect_left_value_already_present():
    """Test bisect_left when value is already in the list.
    
    According to docstring: "If the value is already present, the insertion 
    point will be before (to the left of) any existing values."
    
    For [10, 11, 12, 13, 14], bisect_left(12) should return 2.
    """
    sl = SortedList([10, 11, 12, 13, 14])
    assert sl.bisect_left(12) == 2


def test_bisect_left_multiple_duplicates():
    """Test bisect_left with duplicate values in the list.
    
    For [10, 12, 12, 14], bisect_left(12) should return 1 (before first 12).
    """
    sl = SortedList([10, 12, 12, 14])
    assert sl.bisect_left(12) == 1


def test_bisect_left_string_values():
    """Test bisect_left with string values (like in README example).
    
    For ['a', 'b', 'c', 'd', 'r'], bisect_left('c') should return 2.
    """
    sl = SortedList(['a', 'b', 'c', 'd', 'r'])
    assert sl.bisect_left('c') == 2


def test_bisect_left_boundary_first_element():
    """Test bisect_left at the first element boundary.
    
    For [1, 2, 3, 4, 5], bisect_left(1) should return 0.
    """
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl.bisect_left(1) == 0


def test_bisect_left_boundary_last_element():
    """Test bisect_left at the last element boundary.
    
    For [1, 2, 3, 4, 5], bisect_left(5) should return 4 (before the 5).
    For [1, 2, 3, 4, 5], bisect_left(6) should return 5 (after all elements).
    """
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl.bisect_left(5) == 4
    assert sl.bisect_left(6) == 5


def test_bisect_left_after_add():
    """Test bisect_left after adding elements.
    
    After adding 5 to [1, 2, 3, 4], bisect_left(5) should return 4 (before any 5).
    """
    sl = SortedList([1, 2, 3, 4])
    sl.add(5)
    assert sl.bisect_left(5) == 4
    assert sl.bisect_left(4) == 3
    assert sl.bisect_left(6) == 5