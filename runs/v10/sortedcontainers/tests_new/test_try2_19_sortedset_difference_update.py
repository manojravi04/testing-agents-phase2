from sortedcontainers import SortedSet

def test_difference_update_small_set_many_removals():
    """Test with small set where 4*len(values) > len(_set) should trigger rebuild."""
    ss = SortedSet(range(10))
    values_to_remove = {0, 1, 2, 3}
    result = ss.difference_update(values_to_remove)
    assert result is ss
    assert len(ss) == 6
    assert list(ss) == list(range(4, 10))

def test_difference_update_small_set_few_removals():
    """Test with small set where 4*len(values) <= len(_set) should use discard loop."""
    ss = SortedSet(range(10))
    values_to_remove = {0, 1}
    result = ss.difference_update(values_to_remove)
    assert result is ss
    assert len(ss) == 8
    assert list(ss) == list(range(2, 10))

def test_difference_update_boundary_three_removals():
    """Test boundary with 3 removals from 12-element set: 4*3 = 12."""
    ss = SortedSet(range(12))
    values_to_remove = {0, 1, 2}
    result = ss.difference_update(values_to_remove)
    assert result is ss
    assert len(ss) == 9
    assert list(ss) == list(range(3, 12))

def test_difference_update_boundary_four_removals():
    """Test boundary with 4 removals from 12-element set: 4*4 = 16 > 12."""
    ss = SortedSet(range(12))
    values_to_remove = {0, 1, 2, 3}
    result = ss.difference_update(values_to_remove)
    assert result is ss
    assert len(ss) == 8
    assert list(ss) == list(range(4, 12))

def test_difference_update_with_strings():
    """Test difference_update with string elements."""
    ss = SortedSet('abcdef')
    values_to_remove = {'a', 'c', 'e'}
    result = ss.difference_update(values_to_remove)
    assert result is ss
    assert len(ss) == 3
    assert list(ss) == ['b', 'd', 'f']

def test_difference_update_with_tuples():
    """Test difference_update with tuple elements."""
    ss = SortedSet([(1, 2), (3, 4), (5, 6), (7, 8)])
    values_to_remove = {(1, 2), (5, 6)}
    result = ss.difference_update(values_to_remove)
    assert result is ss
    assert len(ss) == 2
    assert list(ss) == [(3, 4), (7, 8)]

def test_difference_update_preserves_sorted_order_after_rebuild():
    """Test that rebuild path maintains sorted order."""
    ss = SortedSet([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])
    values_to_remove = {10, 20, 30, 40}
    result = ss.difference_update(values_to_remove)
    assert result is ss
    assert len(ss) == 6
    assert list(ss) == [50, 60, 70, 80, 90, 100]
    assert ss[0] == 50
    assert ss[-1] == 100
