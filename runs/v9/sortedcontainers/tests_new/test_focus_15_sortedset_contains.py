from sortedcontainers import SortedSet

def test_contains_empty_set():
    """Test __contains__ with empty sorted set - value should not be found."""
    ss = SortedSet()
    assert 1 not in ss
    assert 'hello' not in ss
    assert len(ss) == 0

def test_contains_after_discard():
    """Test __contains__ after discarding an element."""
    ss = SortedSet([1, 2, 3, 4, 5])
    assert 3 in ss
    ss.discard(3)
    assert 3 not in ss
    assert 2 in ss
    assert 4 in ss
    assert 5 in ss
    assert len(ss) == 4

def test_contains_after_remove():
    """Test __contains__ after removing an element via remove method."""
    ss = SortedSet([1, 2, 3, 4, 5])
    assert 3 in ss
    ss.remove(3)
    assert 3 not in ss
    assert 2 in ss
    assert 4 in ss
    assert len(ss) == 4

def test_contains_with_strings():
    """Test __contains__ with string values."""
    ss = SortedSet(['apple', 'banana', 'cherry'])
    assert 'banana' in ss
    assert 'apple' in ss
    assert 'cherry' in ss
    assert 'date' not in ss
    assert 'apricot' not in ss
    assert len(ss) == 3

def test_contains_with_integers():
    """Test __contains__ with integer values."""
    ss = SortedSet([1, 2, 3, 4, 5])
    assert 1 in ss
    assert 3 in ss
    assert 5 in ss
    assert 0 not in ss
    assert 6 not in ss
    assert 2.5 not in ss
    assert len(ss) == 5
