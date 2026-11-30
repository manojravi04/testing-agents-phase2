from sortedcontainers.sortedset import SortedSet


def test_difference_update_removes_values():
    """Test that difference_update removes values from the set.
    
    From difference_update docstring: removes values from the sorted set.
    """
    temp = SortedSet([1, 2, 3, 4, 5])
    temp.difference_update([3, 4])
    assert 3 not in temp
    assert 4 not in temp
    assert 1 in temp
    assert 5 in temp


def test_update_adds_values():
    """Test that update adds values to the set.
    
    From update docstring: adds values from all iterables.
    """
    temp = SortedSet([1, 2, 3])
    temp.update([4, 5])
    assert 4 in temp
    assert 5 in temp
    assert len(temp) == 5




def test_update_empty():
    """Test update with empty set.
    
    From update docstring: adds values from all iterables.
    """
    temp = SortedSet()
    temp.update([1, 2, 3])
    assert len(temp) == 3
    assert 1 in temp
    assert 2 in temp
    assert 3 in temp






def test_difference_update_with_key():
    """Test difference_update with a key function.
    
    From SortedSet.__init__: key argument defines a callable that extracts
    a comparison key from each value.
    """
    from operator import neg
    temp = SortedSet([1, 2, 3, 4, 5], key=neg)
    temp.difference_update([2, 3])
    assert 2 not in temp
    assert 3 not in temp
    assert 1 in temp
    assert 5 in temp


def test_update_with_key():
    """Test update with a key function.
    
    From SortedSet.__init__: key argument defines a callable that extracts
    a comparison key from each value.
    """
    from operator import neg
    temp = SortedSet([1, 2, 3], key=neg)
    temp.update([4, 5])
    assert 4 in temp
    assert 5 in temp


def test_difference_update_large_set():
    """Test difference_update on a large set.
    
    From SortedSet docstring: operations run in faster than linear time.
    """
    temp = SortedSet(range(1000))
    temp.difference_update(range(100))
    assert 100 in temp
    assert 99 not in temp
    assert len(temp) == 900


def test_update_large_set():
    """Test update on a large set.
    
    From SortedSet docstring: operations run in faster than linear time.
    """
    temp = SortedSet(range(1000))
    temp.update(range(1000, 1010))
    assert 1005 in temp
    assert len(temp) == 1010


def test_difference_update_and_update_chained():
    """Test chaining difference_update and update.
    
    From SortedSet: methods for removing and adding values.
    """
    temp = SortedSet(range(100))
    temp.difference_update(range(10, 20))
    temp.update(range(20, 30))
    assert 5 in temp
    assert 15 not in temp
    assert 25 in temp
    assert len(temp) == 90


def test_update_multiple_iterables():
    """Test update with multiple iterables.
    
    From update docstring: adds values from all iterables.
    """
    temp = SortedSet(range(100))
    temp.update(range(100, 110), range(110, 120))
    assert 105 in temp
    assert 115 in temp
    assert len(temp) == 120


def test_difference_update_is_operator():
    """Test that -= works as difference_update.
    
    From difference_update docstring: corresponds to operator -=.
    """
    temp = SortedSet([1, 2, 3, 4, 5])
    temp -= [3, 4]
    assert 3 not in temp
    assert 4 not in temp


def test_update_is_operator():
    """Test that |= works as update.
    
    From update docstring: corresponds to operator |=.
    """
    temp = SortedSet([1, 2, 3])
    temp |= [4, 5]
    assert 4 in temp
    assert 5 in temp
    assert len(temp) == 5
