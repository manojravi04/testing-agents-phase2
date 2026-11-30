from sortedcontainers import SortedSet


def test_count_value_present():
    """Test count returns 1 when value is in the set.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    For a set, each value appears at most once, so count should be 1 if present.
    """
    ss = SortedSet([1, 2, 3, 4, 5])
    assert ss.count(3) == 1


def test_count_value_absent():
    """Test count returns 0 when value is not in the set.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    For a set, if value is not present, count should be 0.
    """
    ss = SortedSet([1, 2, 3, 4, 5])
    assert ss.count(6) == 0


def test_count_empty_set():
    """Test count on empty set returns 0.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    An empty set has no occurrences of any value.
    """
    ss = SortedSet()
    assert ss.count(1) == 0
    assert ss.count(0) == 0
    assert ss.count(-1) == 0


def test_count_after_add():
    """Test count returns 1 after adding a value.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    After adding a value, it should appear exactly once in the set.
    """
    ss = SortedSet()
    ss.add(10)
    assert ss.count(10) == 1


def test_count_after_remove():
    """Test count returns 0 after removing a value.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    After removing a value, it should have 0 occurrences.
    """
    ss = SortedSet([1, 2, 3])
    ss.remove(2)
    assert ss.count(2) == 0


def test_count_after_discard():
    """Test count returns 0 after discarding a value.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    After discarding a value, it should have 0 occurrences.
    """
    ss = SortedSet([1, 2, 3])
    ss.discard(2)
    assert ss.count(2) == 0


def test_count_after_update():
    """Test count returns 1 after updating with a new value.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    After updating with a new value, it should appear exactly once.
    """
    ss = SortedSet([1, 2])
    ss.update([3, 4])
    assert ss.count(3) == 1
    assert ss.count(4) == 1


def test_count_after_clear():
    """Test count returns 0 after clearing the set.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    After clearing, the set is empty, so count should be 0 for any value.
    """
    ss = SortedSet([1, 2, 3])
    ss.clear()
    assert ss.count(1) == 0
    assert ss.count(2) == 0
    assert ss.count(3) == 0