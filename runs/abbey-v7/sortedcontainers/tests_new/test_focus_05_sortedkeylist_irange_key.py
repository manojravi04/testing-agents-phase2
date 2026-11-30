from sortedcontainers import SortedKeyList

def test_irange_key_min_key_none():
    """Test lines 2188-2190: min_key=None starts from beginning.
    
    When min_key is None, min_pos=0 and min_idx=0, meaning start from
    the very beginning of the list.
    """
    slt = SortedKeyList([1, 2, 3, 4, 5])
    result = list(slt.irange_key(min_key=None, max_key=3))
    assert result == [1, 2, 3]

def test_irange_key_min_key_none_full_range():
    """Test min_key=None with no max_key to get full list.
    
    Both None means start from beginning and go to end.
    """
    slt = SortedKeyList([10, 20, 30, 40, 50])
    result = list(slt.irange_key())
    assert result == [10, 20, 30, 40, 50]

def test_irange_key_max_key_none():
    """Test when max_key is None, defaults to end of list.
    
    When max_key is None, it goes to the last element inclusive.
    """
    slt = SortedKeyList([1, 2, 3, 4, 5])
    result = list(slt.irange_key(min_key=2, max_key=None))
    assert result == [2, 3, 4, 5]

def test_irange_key_inclusive_false_min():
    """Test inclusive=(False, True): exclude minimum, include maximum.
    
    When inclusive[0] is False, we use bisect_right for min_key.
    """
    slt = SortedKeyList([1, 2, 3, 4, 5])
    result = list(slt.irange_key(min_key=2, max_key=4, inclusive=(False, True)))
    assert result == [3, 4]

def test_irange_key_inclusive_false_max():
    """Test inclusive=(True, False): include minimum, exclude maximum.
    
    When inclusive[1] is False, we use bisect_left for max_key.
    """
    slt = SortedKeyList([1, 2, 3, 4, 5])
    result = list(slt.irange_key(min_key=2, max_key=4, inclusive=(True, False)))
    assert result == [2, 3]

def test_irange_key_inclusive_false_both():
    """Test inclusive=(False, False): exclude both minimum and maximum.
    
    Both bounds are exclusive.
    """
    slt = SortedKeyList([1, 2, 3, 4, 5])
    result = list(slt.irange_key(min_key=2, max_key=4, inclusive=(False, False)))
    assert result == [3]

def test_irange_key_reverse_true():
    """Test reverse=True: yield values in reverse order.
    
    The same range but in descending order.
    """
    slt = SortedKeyList([1, 2, 3, 4, 5])
    result = list(slt.irange_key(min_key=2, max_key=4, reverse=True))
    assert result == [4, 3, 2]

def test_irange_key_with_key_function():
    """Test with a key function like the docstring example.
    
    Using key=neg reverses the sort order.
    """
    from operator import neg
    slt = SortedKeyList([11, 12, 13, 14, 15], key=neg)
    result = list(slt.irange_key(-14, -12))
    assert result == [14, 13, 12]

def test_irange_key_out_of_range():
    """Test when range is completely out of bounds.
    
    min_key larger than all values should return empty.
    """
    slt = SortedKeyList([1, 2, 3, 4, 5])
    result = list(slt.irange_key(min_key=10, max_key=20))
    assert result == []

def test_irange_key_single_element():
    """Test with a single-element list.
    
    Edge case: list with only one element.
    """
    slt = SortedKeyList([42])
    result = list(slt.irange_key(42, 42))
    assert result == [42]

def test_irange_key_exact_bound():
    """Test range that matches exactly one element.
    
    min_key and max_key are the same value.
    """
    slt = SortedKeyList([1, 2, 3, 4, 5])
    result = list(slt.irange_key(3, 3))
    assert result == [3]
