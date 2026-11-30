from sortedcontainers import SortedList

def test_islice_empty_list():
    """Test islice on an empty sorted list.
    
    Tests edge case with empty data - should return empty iterator.
    """
    sl = SortedList([])
    result = list(sl.islice(0, 5))
    assert result == []

def test_islice_single_element():
    """Test islice on a single element sorted list.
    
    Tests edge case with minimal data.
    """
    sl = SortedList([42])
    result = list(sl.islice(0, 5))
    assert result == [42]

def test_islice_all_elements():
    """Test islice that returns all elements.
    
    Tests normal case where slice spans the entire list.
    """
    sl = SortedList([1, 2, 3, 4, 5])
    result = list(sl.islice(0, 5))
    assert result == [1, 2, 3, 4, 5]

def test_islice_partial_elements():
    """Test islice that returns partial elements.
    
    Tests normal case where slice is within the list bounds.
    """
    sl = SortedList([1, 2, 3, 4, 5])
    result = list(sl.islice(0, 3))
    assert result == [1, 2, 3]

def test_islice_past_end():
    """Test islice that goes past the end of the list.
    
    Tests boundary case where stop index extends beyond available elements.
    """
    sl = SortedList([1, 2, 3, 4, 5])
    result = list(sl.islice(0, 10))
    assert result == [1, 2, 3, 4, 5]

def test_islice_from_middle():
    """Test islice starting from a non-zero index.
    
    Tests normal case where start index is not at the beginning.
    """
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = list(sl.islice(3, 8))
    assert result == [4, 5, 6, 7, 8]

def test_islice_reverse():
    """Test islice with reverse=True.
    
    Tests the reverse branch of the code.
    """
    sl = SortedList([1, 2, 3, 4, 5])
    result = list(sl.islice(0, 5, reverse=True))
    assert result == [5, 4, 3, 2, 1]

def test_islice_reverse_partial():
    """Test islice with reverse=True and partial range.
    
    Tests reverse with a slice that doesn't span the entire list.
    """
    sl = SortedList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    result = list(sl.islice(3, 8, reverse=True))
    assert result == [8, 7, 6, 5, 4]

def test_islice_reverse_empty():
    """Test islice with reverse=True on empty result range.
    
    Tests reverse when the range would be empty.
    """
    sl = SortedList([1, 2, 3, 4, 5])
    result = list(sl.islice(5, 3, reverse=True))
    assert result == []
