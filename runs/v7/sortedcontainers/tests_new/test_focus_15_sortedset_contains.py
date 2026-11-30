from sortedcontainers import SortedSet


def test_contains_value_present():
    """Test that __contains__ returns True when value is in the set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    assert 3 in ss  # 3 is in the set, expected True per docstring


def test_contains_value_absent():
    """Test that __contains__ returns False when value is not in the set."""
    ss = SortedSet([1, 2, 3, 4, 5])
    assert 7 not in ss  # 7 is not in the set, expected False per docstring


def test_contains_empty_set():
    """Test that __contains__ returns False for empty set."""
    ss = SortedSet()
    assert 1 not in ss  # empty set, expected False per docstring
    assert 0 not in ss  # empty set, expected False per docstring


def test_contains_single_element():
    """Test __contains__ with a single element set."""
    ss = SortedSet([42])
    assert 42 in ss  # single element, expected True per docstring
    assert 41 not in ss  # not in set, expected False per docstring
    assert 43 not in ss  # not in set, expected False per docstring


def test_contains_after_add():
    """Test __contains__ after adding elements."""
    ss = SortedSet()
    ss.add(1)
    ss.add(2)
    ss.add(3)
    assert 1 in ss  # added element, expected True per docstring
    assert 2 in ss  # added element, expected True per docstring
    assert 3 in ss  # added element, expected True per docstring
    assert 4 not in ss  # not added, expected False per docstring


def test_contains_after_discard():
    """Test __contains__ after discarding elements."""
    ss = SortedSet([1, 2, 3, 4, 5])
    ss.discard(3)
    assert 3 not in ss  # discarded element, expected False per docstring
    assert 1 in ss  # still in set, expected True per docstring
    assert 5 in ss  # still in set, expected True per docstring


def test_contains_with_strings():
    """Test __contains__ with string values."""
    ss = SortedSet(['apple', 'banana', 'cherry'])
    assert 'banana' in ss  # string in set, expected True per docstring
    assert 'date' not in ss  # string not in set, expected False per docstring


def test_contains_with_duplicates():
    """Test __contains__ with duplicate values added (set behavior)."""
    ss = SortedSet()
    ss.add(5)
    ss.add(5)  # duplicate add
    ss.add(5)  # duplicate add
    assert 5 in ss  # should be in set, expected True per docstring
    assert len(ss) == 1  # set should only have one 5


def test_contains_negative_numbers():
    """Test __contains__ with negative numbers."""
    ss = SortedSet([-5, -1, 0, 1, 5])
    assert -1 in ss  # negative number in set, expected True per docstring
    assert -10 not in ss  # negative number not in set, expected False per docstring
    assert 0 in ss  # zero in set, expected True per docstring


def test_contains_after_init_with_duplicates():
    """Test __contains__ after initializing with duplicates."""
    ss = SortedSet([3, 1, 2, 1, 3])
    assert 1 in ss  # duplicate value in set, expected True per docstring
    assert 2 in ss  # value in set, expected True per docstring
    assert 3 in ss  # duplicate value in set, expected True per docstring
    assert 4 not in ss  # value not in set, expected False per docstring