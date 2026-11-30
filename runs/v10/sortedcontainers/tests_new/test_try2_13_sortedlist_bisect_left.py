from sortedcontainers import SortedList

def test_bisect_left_negative_numbers():
    """Test bisect_left with negative numbers."""
    sl = SortedList([-10, -5, 0, 5, 10])
    assert sl.bisect_left(-15) == 0
    assert sl.bisect_left(-10) == 0
    assert sl.bisect_left(-8) == 1
    assert sl.bisect_left(0) == 2
    assert sl.bisect_left(5) == 3

def test_bisect_left_with_floats():
    """Test bisect_left with floating point numbers."""
    sl = SortedList([1.0, 2.5, 3.0, 4.5])
    assert sl.bisect_left(0.5) == 0
    assert sl.bisect_left(1.0) == 0
    assert sl.bisect_left(2.0) == 1
    assert sl.bisect_left(2.5) == 1
    assert sl.bisect_left(4.0) == 3
    assert sl.bisect_left(5.0) == 4

def test_bisect_left_with_strings():
    """Test bisect_left with string values."""
    sl = SortedList(['apple', 'banana', 'cherry', 'date'])
    assert sl.bisect_left('a') == 0
    assert sl.bisect_left('apple') == 0
    assert sl.bisect_left('b') == 1
    assert sl.bisect_left('banana') == 1
    assert sl.bisect_left('c') == 2
    assert sl.bisect_left('date') == 3
    assert sl.bisect_left('e') == 4

def test_bisect_left_consistency_with_index():
    """Test bisect_left consistency with index method."""
    sl = SortedList([1, 3, 5, 7, 9])
    for value in [1, 3, 5, 7, 9]:
        idx = sl.bisect_left(value)
        assert sl.index(value) == idx, f'bisect_left({value})={idx} should match index({value})={sl.index(value)}'

def test_bisect_left_after_update():
    """Test bisect_left after update operation."""
    sl = SortedList()
    sl.update([5, 3, 1, 4, 2, 6])
    assert list(sl) == [1, 2, 3, 4, 5, 6]
    assert sl.bisect_left(0) == 0
    assert sl.bisect_left(1) == 0
    assert sl.bisect_left(2) == 1
    assert sl.bisect_left(3) == 2
    assert sl.bisect_left(4) == 3
    assert sl.bisect_left(5) == 4
    assert sl.bisect_left(6) == 5
    assert sl.bisect_left(7) == 6

def test_bisect_left_with_duplicates_after_add():
    """Test bisect_left with duplicates after multiple adds."""
    sl = SortedList()
    sl.add(10)
    sl.add(20)
    sl.add(10)
    sl.add(30)
    sl.add(20)
    sl.add(40)
    assert list(sl) == [10, 10, 20, 20, 30, 40]
    assert sl.bisect_left(10) == 0
    assert sl.bisect_left(20) == 2
    assert sl.bisect_left(30) == 4
    assert sl.bisect_left(40) == 5

def test_bisect_left_boundary_consistency():
    """Test consistency between bisect_left and bisect_right at boundaries."""
    sl = SortedList([1, 2, 3, 4, 5])
    assert sl.bisect_left(0) == sl.bisect_right(0)
    assert sl.bisect_left(1) == sl.bisect_right(0)
    assert sl.bisect_left(2) == sl.bisect_right(1)
    assert sl.bisect_left(3) == sl.bisect_right(2)
    assert sl.bisect_left(4) == sl.bisect_right(3)
    assert sl.bisect_left(5) == sl.bisect_right(4)
    assert sl.bisect_left(6) == sl.bisect_right(5)
