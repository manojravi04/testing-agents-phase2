from sortedcontainers import SortedSet

def test_count_with_strings():
    """Test count with string values.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    Strings are comparable and should work correctly.
    """
    ss = SortedSet(['apple', 'banana', 'cherry'])
    assert ss.count('apple') == 1
    assert ss.count('banana') == 1
    assert ss.count('cherry') == 1
    assert ss.count('date') == 0

def test_count_single_element_set():
    """Test count with a set containing only one element.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    A single-element set should return 1 for that element, 0 for others.
    """
    ss = SortedSet([42])
    assert ss.count(42) == 1
    assert ss.count(41) == 0
    assert ss.count(43) == 0
    assert ss.count(0) == 0
    assert ss.count(100) == 0

def test_count_zero_value():
    """Test count with zero as the value.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    Zero is a valid hashable value that should be counted.
    """
    ss = SortedSet([0, 1, 2, 3])
    assert ss.count(0) == 1
    assert ss.count(0) == 1
    assert ss.count(1) == 1
    assert ss.count(-1) == 0
    assert ss.count(1) == 1

def test_count_with_pop():
    """Test count after pop operation.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    Pop removes an element, so count should become 0 for that element.
    """
    ss = SortedSet([1, 2, 3, 4, 5])
    assert ss.count(3) == 1
    ss.pop()
    assert ss.count(5) == 0
    assert ss.count(3) == 1
    assert ss.count(1) == 1

def test_count_with_intersection():
    """Test count after intersection operation.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    Intersection keeps only common elements, count should reflect that.
    """
    ss = SortedSet([1, 2, 3, 4, 5])
    other = SortedSet([3, 4, 5, 6, 7])
    ss.intersection_update(other)
    assert ss.count(3) == 1
    assert ss.count(2) == 0
    assert ss.count(6) == 0
    assert ss.count(4) == 1

def test_count_with_symmetric_difference():
    """Test count after symmetric difference operation.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    Symmetric difference keeps elements in either set but not both.
    """
    ss = SortedSet([1, 2, 3, 4, 5])
    other = SortedSet([3, 4, 5, 6, 7])
    ss.symmetric_difference_update(other)
    assert ss.count(1) == 1
    assert ss.count(3) == 0
    assert ss.count(6) == 1
    assert ss.count(4) == 0

def test_count_with_repeated_add():
    """Test count after adding the same value multiple times.
    
    Docstring says: "Return number of occurrences of `value` in the sorted set."
    Since it's a set, adding the same value multiple times should not increase count.
    """
    ss = SortedSet()
    ss.add(1)
    ss.add(1)
    ss.add(1)
    ss.add(1)
    assert ss.count(1) == 1
    assert ss.count(2) == 0
    assert len(ss) == 1
