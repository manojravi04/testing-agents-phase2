from sortedcontainers import SortedSet


def test_count_value_in_set():
    """Test count returns 1 when value is present in the sorted set.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    Since it's a set, each value appears at most once, so count should be 1.
    """
    ss = SortedSet([1, 2, 3, 4, 5])
    assert ss.count(3) == 1
    assert ss.count(1) == 1
    assert ss.count(5) == 1


def test_count_value_not_in_set():
    """Test count returns 0 when value is not present in the sorted set.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    If value is not in the set, there are 0 occurrences.
    """
    ss = SortedSet([1, 2, 3, 4, 5])
    assert ss.count(0) == 0
    assert ss.count(6) == 0
    assert ss.count(100) == 0


def test_count_empty_set():
    """Test count on empty sorted set returns 0.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    An empty set has 0 occurrences of any value.
    """
    ss = SortedSet()
    assert ss.count(1) == 0
    assert ss.count('a') == 0
    assert ss.count(0) == 0


def test_count_after_add():
    """Test count returns 1 after adding a value.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    After adding, the value should have 1 occurrence.
    """
    ss = SortedSet()
    ss.add(1)
    ss.add(2)
    ss.add(3)
    assert ss.count(1) == 1
    assert ss.count(2) == 1
    assert ss.count(3) == 1
    assert ss.count(4) == 0


def test_count_after_update():
    """Test count after update operation.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    Update adds values from iterable, each appearing at most once.
    """
    ss = SortedSet([1, 2, 3])
    ss.update([4, 5, 6])
    assert ss.count(1) == 1
    assert ss.count(4) == 1
    assert ss.count(5) == 1
    assert ss.count(7) == 0


def test_count_after_discard():
    """Test count after discard operation.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    Discard removes a value if present, reducing count to 0.
    """
    ss = SortedSet([1, 2, 3, 4, 5])
    ss.discard(3)
    assert ss.count(3) == 0
    assert ss.count(1) == 1
    assert ss.count(5) == 1


def test_count_after_remove():
    """Test count after remove operation.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    Remove removes a value if present, reducing count to 0.
    """
    ss = SortedSet([1, 2, 3, 4, 5])
    ss.remove(3)
    assert ss.count(3) == 0
    assert ss.count(1) == 1
    assert ss.count(5) == 1


def test_count_with_different_types():
    """Test count works with different value types.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    Values can be strings, numbers, etc.
    """
    ss = SortedSet(['a', 'b', 'c'])
    assert ss.count('a') == 1
    assert ss.count('x') == 0
    assert ss.count(1) == 0
    assert ss.count(0) == 0