from sortedcontainers import SortedSet

def test_update_after_add_then_update():
    """Test update after adding individual values.
    
    Build up state with add, then test update behavior.
    """
    ss = SortedSet([1, 2, 3])
    ss.add(4)
    ss.add(5)
    ss.add(6)
    result = ss.update([7, 8, 9, 10])
    assert result is ss
    assert len(ss) == 10
    assert list(ss) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def test_update_clear_then_add():
    """Test update after clearing the set.
    
    Clear the set (len(_set) = 0), then update should trigger rebuild.
    """
    ss = SortedSet(range(100))
    ss.clear()
    result = ss.update([1, 2, 3, 4, 5])
    assert result is ss
    assert len(ss) == 5
    assert list(ss) == [1, 2, 3, 4, 5]

def test_update_chain_with_getitem():
    """Test update followed by getitem access.
    
    Verify values are accessible after update.
    """
    ss = SortedSet(range(10))
    ss.update([10, 11, 12, 13, 14])
    assert ss[5] == 5
    assert ss[10] == 10
    assert ss[14] == 14
    assert len(ss) == 15

def test_update_empty_set_then_multiple_updates():
    """Test multiple updates starting from empty set.
    
    First update triggers rebuild, subsequent updates may or may not.
    """
    ss = SortedSet()
    ss.update([1, 2, 3])
    assert len(ss) == 3
    ss.update([4, 5])
    assert len(ss) == 5
    ss.update([6, 7, 8, 9, 10])
    assert len(ss) == 10
    assert list(ss) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def test_update_with_generator():
    """Test update with a generator as iterable.
    
    Generators are iterated once, values should be collected correctly.
    """
    ss = SortedSet([1, 3, 5])
    result = ss.update((x for x in range(2, 6)))
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5]

def test_update_with_reversed_iterable():
    """Test update with a reversed iterable.
    
    Values should be sorted regardless of input order.
    """
    ss = SortedSet([5, 3, 1])
    result = ss.update(reversed([2, 4, 6]))
    assert result is ss
    assert list(ss) == [1, 2, 3, 4, 5, 6]

def test_update_with_string_iterable():
    """Test update with a string iterable.
    
    String characters should be treated as individual values.
    """
    ss = SortedSet(['a', 'c', 'e'])
    result = ss.update('bd')
    assert result is ss
    assert list(ss) == ['a', 'b', 'c', 'd', 'e']
