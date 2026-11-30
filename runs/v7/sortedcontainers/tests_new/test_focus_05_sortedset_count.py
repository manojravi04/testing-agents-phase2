from sortedcontainers import SortedSet


def test_count_value_present():
    """Test count returns 1 when value is in the set.
    
    Expected: 1 (value exists in set)
    """
    ss = SortedSet([1, 2, 3])
    assert ss.count(2) == 1


def test_count_value_absent():
    """Test count returns 0 when value is not in the set.
    
    Expected: 0 (value does not exist in set)
    This tests the critical bug where the implementation returns 1 instead of 0.
    """
    ss = SortedSet([1, 2, 3])
    assert ss.count(4) == 0


def test_count_empty_set():
    """Test count on empty set returns 0 for any value.
    
    Expected: 0 (empty set contains no values)
    """
    ss = SortedSet()
    assert ss.count(1) == 0
    assert ss.count(100) == 0


def test_count_single_element():
    """Test count on single element set.
    
    Expected: 1 for the element present, 0 for absent element
    """
    ss = SortedSet([5])
    assert ss.count(5) == 1
    assert ss.count(3) == 0


def test_count_after_add():
    """Test count after adding elements.
    
    Expected: 1 for added value, 0 for non-added value
    """
    ss = SortedSet()
    ss.add(1)
    assert ss.count(1) == 1
    assert ss.count(2) == 0


def test_count_after_update():
    """Test count after update operation.
    
    Expected: 1 for values in updated set, 0 for values not in set
    """
    ss = SortedSet([1, 2, 3])
    ss.update([4, 5])
    assert ss.count(1) == 1
    assert ss.count(6) == 0


def test_count_after_remove():
    """Test count after remove operation.
    
    Expected: 0 for removed value, 1 for remaining values
    """
    ss = SortedSet([1, 2, 3])
    ss.remove(2)
    assert ss.count(2) == 0
    assert ss.count(1) == 1
    assert ss.count(3) == 1


def test_count_with_string_values():
    """Test count with string values.
    
    Expected: 1 for present string, 0 for absent string
    """
    ss = SortedSet(['a', 'b', 'c'])
    assert ss.count('b') == 1
    assert ss.count('d') == 0