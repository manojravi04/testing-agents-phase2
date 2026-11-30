from sortedcontainers import SortedList

def test_contains_empty_list():
    """Test __contains__ on an empty SortedList - _maxes is empty."""
    sl = SortedList()
    assert 1 not in sl
    assert 0 not in sl
    assert -1 not in sl
    sl._check()

def test_contains_single_element():
    """Test __contains__ on a single element list."""
    sl = SortedList([5])
    assert 5 in sl
    assert 4 not in sl
    assert 6 not in sl
    sl._check()

def test_contains_multiple_elements():
    """Test __contains__ on a list with multiple elements."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert 1 in sl
    assert 3 in sl
    assert 5 in sl
    assert 0 not in sl
    assert 6 not in sl
    assert 2.5 not in sl
    sl._check()

def test_contains_with_duplicates():
    """Test __contains__ with duplicate values."""
    sl = SortedList([1, 1, 1, 2, 2])
    assert 1 in sl
    assert 2 in sl
    assert 0 not in sl
    assert 3 not in sl
    sl._check()

def test_contains_with_negative_numbers():
    """Test __contains__ with negative numbers."""
    sl = SortedList([-5, -3, -1, 0, 1, 3, 5])
    assert -5 in sl
    assert -1 in sl
    assert 0 in sl
    assert 5 in sl
    assert -6 not in sl
    assert 6 not in sl
    sl._check()

def test_contains_with_strings():
    """Test __contains__ with string values."""
    sl = SortedList(['a', 'b', 'c'])
    assert 'a' in sl
    assert 'c' in sl
    assert 'b' in sl
    assert 'd' not in sl
    sl._check()

def test_contains_with_floats():
    """Test __contains__ with float values."""
    sl = SortedList([1.5, 2.5, 3.5])
    assert 1.5 in sl
    assert 3.5 in sl
    assert 2.0 not in sl
    assert 2.5 in sl
    assert 4.0 not in sl
    sl._check()

def test_contains_after_add():
    """Test __contains__ after adding elements."""
    sl = SortedList()
    sl.add(10)
    assert 10 in sl
    sl.add(5)
    assert 5 in sl
    assert 10 in sl
    sl.add(1)
    assert 1 in sl
    assert 5 in sl
    assert 10 in sl
    sl._check()

def test_contains_after_update():
    """Test __contains__ after updating with multiple values."""
    sl = SortedList()
    sl.update([1, 3, 5, 7, 9])
    assert 1 in sl
    assert 5 in sl
    assert 9 in sl
    assert 2 not in sl
    assert 4 not in sl
    sl._check()

def test_contains_boundary_values():
    """Test __contains__ at boundary values."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert 0 not in sl
    assert 1 in sl
    assert 5 in sl
    assert 6 not in sl
    sl._check()

def test_contains_with_large_list():
    """Test __contains__ on a large list to verify O(log n) behavior."""
    sl = SortedList(range(10000))
    assert 0 in sl
    assert 5000 in sl
    assert 9999 in sl
    assert -1 not in sl
    assert 10000 not in sl
    sl._check()

def test_contains_three_elements():
    """Test __contains__ with exactly three elements - edge case for bisect."""
    sl = SortedList([10, 20, 30])
    assert 10 in sl
    assert 20 in sl
    assert 30 in sl
    assert 5 not in sl
    assert 15 not in sl
    assert 25 not in sl
    assert 35 not in sl
    sl._check()

def test_contains_values_above_max():
    """Test __contains__ with values above the maximum element."""
    sl = SortedList([1, 5, 10])
    assert 11 not in sl
    assert 100 not in sl
    sl._check()

def test_contains_values_below_min():
    """Test __contains__ with values below the minimum element."""
    sl = SortedList([1, 5, 10])
    assert 0 not in sl
    assert -100 not in sl
    sl._check()

def test_contains_with_zero():
    """Test __contains__ with zero as a value."""
    sl = SortedList([-1, 0, 1])
    assert 0 in sl
    assert -1 in sl
    assert 1 in sl
    assert -2 not in sl
    assert 2 not in sl
    sl._check()

def test_contains_with_empty_string():
    """Test __contains__ with empty string."""
    sl = SortedList(['', 'a', 'b'])
    assert '' in sl
    assert 'a' in sl
    assert 'b' in sl
    assert 'c' not in sl
    sl._check()
