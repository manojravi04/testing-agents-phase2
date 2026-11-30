from sortedcontainers import SortedList

def test_irange_with_none_minimum():
    """Test irange with minimum=None - triggers lines 1109, 1110, 1111."""
    sl = SortedList('abcdefghij')
    it = sl.irange(minimum=None, maximum='f')
    assert list(it) == ['a', 'b', 'c', 'd', 'e', 'f']

def test_irange_with_none_minimum_and_none_maximum():
    """Test irange with both minimum and maximum as None."""
    sl = SortedList('abcdefghij')
    it = sl.irange(minimum=None, maximum=None)
    assert list(it) == ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']

def test_irange_with_minimum_none_inclusive_false():
    """Test irange with minimum=None and inclusive[0]=False."""
    sl = SortedList('abcdefghij')
    it = sl.irange(minimum=None, maximum='f', inclusive=(False, True))
    assert list(it) == ['b', 'c', 'd', 'e', 'f']

def test_irange_with_minimum_none_inclusive_true():
    """Test irange with minimum=None and inclusive[0]=True (default)."""
    sl = SortedList('abcdefghij')
    it = sl.irange(minimum=None, maximum='f', inclusive=(True, True))
    assert list(it) == ['a', 'b', 'c', 'd', 'e', 'f']

def test_irange_with_none_minimum_and_none_maximum_reverse():
    """Test irange with both None and reverse=True."""
    sl = SortedList('abcdefghij')
    it = sl.irange(minimum=None, maximum=None, reverse=True)
    assert list(it) == ['j', 'i', 'h', 'g', 'f', 'e', 'd', 'c', 'b', 'a']

def test_irange_with_minimum_none_and_maximum_specific():
    """Test irange with minimum=None and a specific maximum."""
    sl = SortedList('abcdefghij')
    it = sl.irange(minimum=None, maximum='e')
    assert list(it) == ['a', 'b', 'c', 'd', 'e']

def test_irange_with_minimum_none_maximum_none_empty_list():
    """Test irange with both None on an empty list."""
    sl = SortedList()
    it = sl.irange(minimum=None, maximum=None)
    assert list(it) == []

def test_irange_with_minimum_none_specific_minimum_and_maximum():
    """Test irange with minimum=None but specific maximum."""
    sl = SortedList('abcdefghij')
    it = sl.irange(minimum=None, maximum='c')
    assert list(it) == ['a', 'b', 'c']

def test_irange_with_minimum_none_and_reverse():
    """Test irange with minimum=None and reverse=True."""
    sl = SortedList('abcdefghij')
    it = sl.irange(minimum=None, maximum='f', reverse=True)
    assert list(it) == ['f', 'e', 'd', 'c', 'b', 'a']

def test_irange_with_minimum_none_and_maximum_beyond():
    """Test irange with minimum=None and maximum beyond list end."""
    sl = SortedList('abcdefghij')
    it = sl.irange(minimum=None, maximum='z')
    assert list(it) == ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']

def test_irange_with_minimum_none_and_maximum_before_start():
    """Test irange with minimum=None and maximum before first element."""
    sl = SortedList('abcdefghij')
    it = sl.irange(minimum=None, maximum='a')
    assert list(it) == ['a']

def test_irange_with_minimum_none_and_maximum_just_past_first():
    """Test irange with minimum=None and maximum just past first element."""
    sl = SortedList('abcdefghij')
    it = sl.irange(minimum=None, maximum='b')
    assert list(it) == ['a', 'b']
