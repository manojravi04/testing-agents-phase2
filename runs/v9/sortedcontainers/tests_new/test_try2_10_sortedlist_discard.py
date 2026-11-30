from sortedcontainers import SortedList

def test_discard_value_not_in_list():
    """Test discarding a value that doesn't exist - should do nothing."""
    sl = SortedList([1, 3, 5, 7])
    sl.discard(2)
    assert sl == [1, 3, 5, 7]
    assert 2 not in sl

def test_discard_value_at_beginning():
    """Test discarding the first value in the sorted list."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(1)
    assert sl == [2, 3, 4, 5]
    assert sl[0] == 2

def test_discard_value_at_end():
    """Test discarding the last value in the sorted list."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(5)
    assert sl == [1, 2, 3, 4]
    assert sl[-1] == 4

def test_discard_value_in_middle():
    """Test discarding a value in the middle of the sorted list."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(3)
    assert sl == [1, 2, 4, 5]

def test_discard_multiple_times():
    """Test discarding the same value multiple times."""
    sl = SortedList([1, 2, 3, 3, 3, 4, 5])
    sl.discard(3)
    sl.discard(3)
    sl.discard(3)
    assert sl == [1, 2, 4, 5]

def test_discard_empty_list():
    """Test discarding from an empty sorted list."""
    sl = SortedList()
    sl.discard(1)
    sl.discard(100)
    assert sl == []

def test_discard_with_update():
    """Test discarding after updating the list with new values."""
    sl = SortedList([1, 2, 3])
    sl.update([5, 6, 7])
    sl.discard(3)
    assert sl == [1, 2, 5, 6, 7]

def test_discard_with_clear():
    """Test discarding after clearing the list."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.clear()
    sl.discard(1)
    assert sl == []

def test_discard_with_add():
    """Test discarding after adding new values."""
    sl = SortedList([1, 2, 3])
    sl.add(10)
    sl.add(5)
    sl.discard(2)
    assert sl == [1, 3, 5, 10]

def test_discard_with_remove():
    """Test discarding after removing a value."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.remove(3)
    sl.discard(5)
    assert sl == [1, 2, 4]

def test_discard_with_pop():
    """Test discarding after popping a value."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.pop()
    sl.discard(5)
    assert sl == [1, 2, 3, 4]

def test_discard_preserves_sort_order():
    """Test that discarding maintains sorted order."""
    sl = SortedList([1, 5, 2, 10, 3, 15, 4, 20])
    sl.discard(10)
    sl.discard(15)
    sl.discard(20)
    assert sl == [1, 2, 3, 4, 5]
    assert sl[0] < sl[1] < sl[2] < sl[3] < sl[4]

def test_discard_with_large_values():
    """Test discarding with large integer values."""
    sl = SortedList([1000000, 2000000, 3000000])
    sl.discard(2000000)
    assert sl == [1000000, 3000000]

def test_discard_with_negative_values():
    """Test discarding negative values."""
    sl = SortedList([-5, -3, -1, 0, 1, 3])
    sl.discard(-3)
    sl.discard(0)
    assert sl == [-5, -1, 1, 3]

def test_discard_with_float_values():
    """Test discarding float values."""
    sl = SortedList([1.1, 2.2, 3.3, 4.4])
    sl.discard(2.2)
    assert sl == [1.1, 3.3, 4.4]

def test_discard_with_index_operations():
    """Test discarding and then using index operations."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(3)
    assert sl[2] == 4
    assert sl.index(4) == 2
