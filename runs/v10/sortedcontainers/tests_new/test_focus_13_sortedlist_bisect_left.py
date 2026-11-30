from sortedcontainers import SortedList

def test_bisect_left_first_element():
    """Test bisect_left returns 0 when value is less than first element."""
    sl = SortedList([10, 20, 30])
    assert sl.bisect_left(5) == 0
    assert sl.bisect_left(9) == 0

def test_bisect_left_exact_match():
    """Test bisect_left returns index before existing value.
    
    If value is already present, insertion point is before any existing values.
    """
    sl = SortedList([10, 11, 12, 13, 14])
    assert sl.bisect_left(12) == 2
    assert sl.bisect_left(11) == 1
    assert sl.bisect_left(10) == 0

def test_bisect_left_between_elements():
    """Test bisect_left returns index between two elements."""
    sl = SortedList([10, 20, 30])
    assert sl.bisect_left(15) == 1
    assert sl.bisect_left(25) == 2

def test_bisect_left_last_element():
    """Test bisect_left returns len when value is greater than all elements."""
    sl = SortedList([10, 20, 30])
    assert sl.bisect_left(35) == 3
    assert sl.bisect_left(30) == 2

def test_bisect_left_with_duplicates():
    """Test bisect_left with duplicate values returns first position."""
    sl = SortedList([10, 10, 10, 20])
    assert sl.bisect_left(10) == 0
    assert sl.bisect_left(20) == 3

def test_bisect_left_single_element():
    """Test bisect_left on list with single element."""
    sl = SortedList([10])
    assert sl.bisect_left(5) == 0
    assert sl.bisect_left(10) == 0
    assert sl.bisect_left(15) == 1

def test_bisect_left_after_add():
    """Test bisect_left returns correct index after adding elements."""
    sl = SortedList()
    sl.add(5)
    sl.add(10)
    sl.add(15)
    assert sl.bisect_left(5) == 0
    assert sl.bisect_left(10) == 1
    assert sl.bisect_left(15) == 2
    assert sl.bisect_left(7) == 1
    assert sl.bisect_left(12) == 2
