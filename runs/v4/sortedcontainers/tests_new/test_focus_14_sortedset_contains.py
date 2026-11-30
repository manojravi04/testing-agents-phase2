from sortedcontainers import SortedSet

def test_contains_in_empty_set():
    """Test that __contains__ returns False for empty set."""
    ss = SortedSet()
    assert 1 not in ss
    assert 'a' not in ss
    assert None not in ss

def test_contains_after_add_multiple():
    """Test __contains__ with multiple elements."""
    ss = SortedSet()
    ss.add(1)
    ss.add(2)
    ss.add(3)
    assert 1 in ss
    assert 2 in ss
    assert 3 in ss
    assert 4 not in ss
    assert 0 not in ss

def test_contains_with_different_types():
    """Test __contains__ with various comparable types."""
    ss = SortedSet(['a', 'b', 'c', 'd'])
    assert 'a' in ss
    assert 'b' in ss
    assert 'c' in ss
    assert 'd' in ss
    assert 'e' not in ss
    assert 'a' not in ss

def test_contains_after_update():
    """Test __contains__ after update with multiple values."""
    ss = SortedSet()
    ss.update([1, 2, 3, 4, 5])
    assert 1 in ss
    assert 3 in ss
    assert 5 in ss
    assert 6 not in ss

def test_contains_after_discard():
    """Test __contains__ returns False after discarding element."""
    ss = SortedSet([1, 2, 3])
    ss.discard(2)
    assert 1 in ss
    assert 2 not in ss
    assert 3 in ss

def test_contains_after_remove():
    """Test __contains__ returns False after removing element."""
    ss = SortedSet([1, 2, 3])
    ss.remove(2)
    assert 1 in ss
    assert 2 not in ss
    assert 3 in ss

def test_contains_boundary_values():
    """Test __contains__ with boundary values."""
    ss = SortedSet([0, 1, 2, 3, 4, 5])
    assert 0 in ss
    assert 1 in ss
    assert 2 in ss
    assert 3 in ss
    assert 4 in ss
    assert 5 in ss
    assert -1 not in ss
    assert 6 not in ss

def test_contains_with_negative_numbers():
    """Test __contains__ with negative numbers."""
    ss = SortedSet([-5, -3, -1, 0, 1, 3, 5])
    assert -5 in ss
    assert -3 in ss
    assert 0 in ss
    assert 1 in ss
    assert 5 in ss
    assert -2 not in ss
    assert 2 not in ss

def test_contains_after_clear():
    """Test __contains__ returns False for all values after clear."""
    ss = SortedSet([1, 2, 3, 4, 5])
    ss.clear()
    assert 1 not in ss
    assert 2 not in ss
    assert 3 not in ss
    assert 4 not in ss
    assert 5 not in ss

def test_contains_with_string_elements():
    """Test __contains__ with string elements."""
    ss = SortedSet(['apple', 'banana', 'cherry'])
    assert 'apple' in ss
    assert 'banana' in ss
    assert 'cherry' in ss
    assert 'date' not in ss
    assert 'apple' not in ss

def test_contains_with_floats():
    """Test __contains__ with float elements."""
    ss = SortedSet([1.0, 2.0, 3.0, 4.0])
    assert 1.0 in ss
    assert 2.0 in ss
    assert 3.0 in ss
    assert 4.0 in ss
    assert 0.0 not in ss
    assert 5.0 not in ss
