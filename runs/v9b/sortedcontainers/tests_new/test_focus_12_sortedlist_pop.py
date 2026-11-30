from sortedcontainers import SortedList

def test_pop_first_index_zero():
    """Test pop(0) removes first element."""
    sl = SortedList([1, 2, 3])
    val = sl.pop(0)
    assert val == 1
    assert list(sl) == [2, 3]

def test_pop_last_index_default():
    """Test pop() without arguments removes last element."""
    sl = SortedList([1, 2, 3])
    val = sl.pop()
    assert val == 3
    assert list(sl) == [1, 2]

def test_pop_negative_index():
    """Test pop with negative index."""
    sl = SortedList([1, 2, 3, 4, 5])
    val = sl.pop(-1)
    assert val == 5
    assert list(sl) == [1, 2, 3, 4]

def test_pop_negative_index_second_last():
    """Test pop(-2) on a list."""
    sl = SortedList([1, 2, 3, 4, 5])
    val = sl.pop(-2)
    assert val == 4
    assert list(sl) == [1, 2, 3, 5]

def test_pop_index_one():
    """Test pop(1) removes second element."""
    sl = SortedList([1, 2, 3, 4, 5])
    val = sl.pop(1)
    assert val == 2
    assert list(sl) == [1, 3, 4, 5]

def test_pop_multiple_operations():
    """Test pop with multiple sequential operations."""
    sl = SortedList([5, 3, 1, 4, 2])
    val1 = sl.pop(0)
    assert val1 == 1
    assert list(sl) == [2, 3, 4, 5]
    val2 = sl.pop()
    assert val2 == 5
    assert list(sl) == [2, 3, 4]
    val3 = sl.pop(1)
    assert val3 == 3
    assert list(sl) == [2, 4]

def test_pop_after_update():
    """Test pop after updating the list with multiple elements."""
    sl = SortedList()
    sl.update([5, 3, 1, 4, 2])
    val = sl.pop(0)
    assert val == 1
    assert list(sl) == [2, 3, 4, 5]
    val = sl.pop(1)
    assert val == 3
    assert list(sl) == [2, 4, 5]

def test_pop_index_zero_boundary():
    """Test pop(0) on list with single element."""
    sl = SortedList([1])
    val = sl.pop(0)
    assert val == 1
    assert list(sl) == []

def test_pop_last_boundary():
    """Test pop() on list with single element."""
    sl = SortedList([1])
    val = sl.pop()
    assert val == 1
    assert list(sl) == []

def test_pop_two_elements_first():
    """Test pop(0) on two-element list."""
    sl = SortedList([1, 2])
    val = sl.pop(0)
    assert val == 1
    assert list(sl) == [2]

def test_pop_two_elements_last():
    """Test pop() on two-element list."""
    sl = SortedList([1, 2])
    val = sl.pop()
    assert val == 2
    assert list(sl) == [1]

def test_pop_two_elements_middle():
    """Test pop(1) on two-element list."""
    sl = SortedList([1, 2])
    val = sl.pop(1)
    assert val == 2
    assert list(sl) == [1]

def test_pop_string_list():
    """Test pop on string list."""
    sl = SortedList(['e', 'a', 'c', 'd', 'b'])
    val = sl.pop()
    assert val == 'e'
    assert list(sl) == ['a', 'b', 'c', 'd']

def test_pop_string_list_index():
    """Test pop with index on string list."""
    sl = SortedList(['e', 'a', 'c', 'd', 'b'])
    val = sl.pop(2)
    assert val == 'c'
    assert list(sl) == ['a', 'b', 'd', 'e']

def test_pop_after_remove():
    """Test pop after using remove method."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.remove(3)
    val = sl.pop(1)
    assert val == 2
    assert list(sl) == [1, 4, 5]

def test_pop_after_discard():
    """Test pop after using discard method."""
    sl = SortedList([1, 2, 3, 4, 5])
    sl.discard(3)
    val = sl.pop(0)
    assert val == 1
    assert list(sl) == [2, 4, 5]

def test_pop_after_clear_partial():
    """Test pop after partial clear (using slice deletion)."""
    sl = SortedList([1, 2, 3, 4, 5])
    del sl[2]
    val = sl.pop()
    assert val == 5
    assert list(sl) == [1, 2, 4]
