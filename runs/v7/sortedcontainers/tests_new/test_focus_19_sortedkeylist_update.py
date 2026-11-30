from sortedcontainers import SortedKeyList

def test_update_small_list_many_values_triggers_rebuild():
    """Test rebuild path: small existing list, many values added.
    
    When len(values) * 4 >= self._len, the rebuild path is taken.
    With self._len=1 and len(values)=10: 10*4=40 >= 1, rebuild triggers.
    """
    skl = SortedKeyList()
    skl.update([5])
    skl.update([10, 9, 8, 7, 6, 1, 2, 3, 4, 5])
    assert list(skl) == [1, 2, 3, 4, 5, 5, 6, 7, 8, 9, 10]
    assert len(skl) == 11

def test_update_empty_existing_list():
    """Test update on empty list.
    
    With self._len=0 and len(values)=5: 5*4=20 >= 0, rebuild path.
    """
    skl = SortedKeyList()
    skl.update([5, 3, 1, 4, 2])
    assert list(skl) == [1, 2, 3, 4, 5]
    assert len(skl) == 5

def test_update_with_key_function():
    """Test update with key function (from documentation example).
    
    Documentation shows:
    >>> skl = SortedKeyList(key=neg)
    >>> skl.update([3, 1, 2])
    >>> skl
    SortedKeyList([3, 2, 1], key=<built-in function neg>)
    """
    from operator import neg
    skl = SortedKeyList(key=neg)
    skl.update([3, 1, 2])
    assert list(skl) == [3, 2, 1]
    assert skl.key == neg

def test_update_with_duplicates():
    """Test update with duplicate values."""
    skl = SortedKeyList()
    skl.update([3, 1, 2, 1, 3])
    assert list(skl) == [1, 1, 2, 3, 3]
    assert len(skl) == 5

def test_update_mixed_existing_and_new_values():
    """Test update with existing and new values mixed."""
    skl = SortedKeyList([10, 20, 30])
    skl.update([1, 2])
    assert list(skl) == [1, 2, 10, 20, 30]
    assert len(skl) == 5
