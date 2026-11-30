from sortedcontainers import SortedSet
import pytest


def test_contains_present_value():
    """Test that __contains__ returns True for values in the set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    # 3 is in the set, so 3 in ss should be True
    assert 3 in ss


def test_contains_absent_value():
    """Test that __contains__ returns False for values not in the set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    # 10 is not in the set, so 10 in ss should be False
    assert 10 not in ss


def test_contains_empty_set():
    """Test that __contains__ returns False for any value in an empty set."""
    ss = SortedSet()
    # Empty set contains no values, so 0 in ss should be False
    assert 0 not in ss
    assert "hello" not in ss


def test_contains_single_element_set():
    """Test that __contains__ works correctly for a set with one element."""
    ss = SortedSet([42])
    # 42 is the only element, so 42 in ss should be True
    assert 42 in ss
    # Any other value should not be in the set
    assert 41 not in ss
    assert 43 not in ss


def test_contains_after_add():
    """Test that __contains__ returns True after adding a value."""
    ss = SortedSet()
    # Initially empty, so 5 in ss should be False
    assert 5 not in ss
    # After adding 5, 5 in ss should be True
    ss.add(5)
    assert 5 in ss


def test_contains_after_discard():
    """Test that __contains__ returns False after discarding a value."""
    ss = SortedSet([1, 2, 3, 4, 5])
    # 3 is in the set, so 3 in ss should be True
    assert 3 in ss
    # After discarding 3, 3 in ss should be False
    ss.discard(3)
    assert 3 not in ss


def test_contains_after_remove():
    """Test that __contains__ returns False after removing a value."""
    ss = SortedSet([1, 2, 3, 4, 5])
    # 3 is in the set, so 3 in ss should be True
    assert 3 in ss
    # After removing 3, 3 in ss should be False
    ss.remove(3)
    assert 3 not in ss


def test_contains_unhashable_raises():
    """Test that __contains__ raises TypeError for unhashable values."""
    ss = SortedSet([1, 2, 3])
    # Lists are not hashable and cannot be in a SortedSet
    with pytest.raises(TypeError):
        _ = [1, 2] in ss