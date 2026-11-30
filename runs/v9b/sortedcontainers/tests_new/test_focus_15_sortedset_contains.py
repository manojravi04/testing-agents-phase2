from sortedcontainers import SortedSet


def test_contains_empty_set():
    """Test that empty set returns False for any value."""
    ss = SortedSet()
    assert 1 not in ss
    assert "hello" not in ss
    assert -1 not in ss


def test_contains_single_element():
    """Test that single element set correctly contains that element."""
    ss = SortedSet([1])
    assert 1 in ss
    assert 2 not in ss
    assert 0 not in ss


def test_contains_multiple_elements():
    """Test that set with multiple elements contains correct elements."""
    ss = SortedSet([1, 2, 3, 4, 5])
    assert 1 in ss
    assert 3 in ss
    assert 5 in ss
    assert 0 not in ss
    assert 6 not in ss
    assert 2.5 not in ss


def test_contains_after_add():
    """Test that elements added after creation are found."""
    ss = SortedSet()
    ss.add(10)
    assert 10 in ss
    assert 20 not in ss


def test_contains_after_discard():
    """Test that discarded elements are not found."""
    ss = SortedSet([1, 2, 3])
    ss.discard(2)
    assert 1 in ss
    assert 2 not in ss
    assert 3 in ss


def test_contains_with_negative_values():
    """Test that negative values work correctly."""
    ss = SortedSet([-5, -1, 0, 1, 5])
    assert -5 in ss
    assert -1 in ss
    assert 0 in ss
    assert 1 in ss
    assert 5 in ss
    assert -10 not in ss
    assert 10 not in ss


def test_contains_with_string_values():
    """Test that string values work correctly."""
    ss = SortedSet(["a", "b", "c"])
    assert "a" in ss
    assert "b" in ss
    assert "c" in ss
    assert "d" not in ss
    assert "" not in ss


def test_contains_after_update():
    """Test that elements from update are found."""
    ss = SortedSet([1, 2])
    ss.update([3, 4, 5])
    assert 1 in ss
    assert 2 in ss
    assert 3 in ss
    assert 4 in ss
    assert 5 in ss
    assert 0 not in ss
    assert 6 not in ss