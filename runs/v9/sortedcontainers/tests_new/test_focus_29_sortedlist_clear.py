from sortedcontainers import SortedList

def test_clear_removes_all_values():
    """Test that clear removes all values from the sorted list."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []

def test_clear_empty_list():
    """Test that clear on empty list has no effect."""
    sl = SortedList()
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []

def test_clear_single_element():
    """Test that clear removes the single element."""
    sl = SortedList([42])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []

def test_clear_then_add():
    """Test that values can be added after clear."""
    sl = SortedList([1, 2, 3])
    sl.clear()
    sl.add(1)
    sl.add(2)
    assert len(sl) == 2
    assert list(sl) == [1, 2]

def test_clear_then_add_multiple():
    """Test that multiple values can be added after clear."""
    sl = SortedList([5, 4, 3, 2, 1])
    sl.clear()
    sl.add(10)
    sl.add(5)
    sl.add(1)
    assert len(sl) == 3
    assert list(sl) == [1, 5, 10]

def test_clear_with_duplicates():
    """Test that clear removes all values including duplicates."""
    sl = SortedList([1, 1, 1, 2, 2, 3])
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []

def test_clear_with_large_list():
    """Test that clear works on a larger list."""
    sl = SortedList(range(100))
    sl.clear()
    assert len(sl) == 0
    assert list(sl) == []
