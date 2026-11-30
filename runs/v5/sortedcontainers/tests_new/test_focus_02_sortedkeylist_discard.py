import pytest
from sortedcontainers import SortedKeyList
from operator import neg


def test_discard_existing_value():
    """Test discard removes an existing value."""
    skl = SortedKeyList([5, 4, 3, 2, 1])
    assert len(skl) == 5
    skl.discard(3)
    assert len(skl) == 4
    assert 3 not in skl
    assert list(skl) == [1, 2, 4, 5]


def test_discard_nonexistent_value():
    """Test discard does nothing when value is not a member."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    initial_len = len(skl)
    skl.discard(10)
    assert len(skl) == initial_len
    assert 10 not in skl


def test_discard_empty_list():
    """Test discard on an empty sorted-key list."""
    skl = SortedKeyList()
    initial_len = len(skl)
    skl.discard(5)
    assert len(skl) == initial_len


def test_discard_with_key_function():
    """Test discard with a key function that creates multiple sublists."""
    skl = SortedKeyList([5, 4, 3, 2, 1], key=neg)
    # With key=neg: 5->-5, 4->-4, 3->-3, 2->-2, 1->-1
    # Sorted by key: [-5, -4, -3, -2, -1] -> values [5, 4, 3, 2, 1]
    assert list(skl) == [5, 4, 3, 2, 1]
    skl.discard(3)
    assert list(skl) == [5, 4, 2, 1]
    assert 3 not in skl


def test_discard_multiple_times():
    """Test discard multiple times - second call should do nothing."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    initial_len = len(skl)
    skl.discard(3)
    assert len(skl) == initial_len - 1
    skl.discard(3)  # Should not raise, should do nothing
    assert len(skl) == initial_len - 1


def test_discard_with_duplicate_keys():
    """Test discard when multiple items have the same key value."""
    skl = SortedKeyList([1, 2, 1, 3, 2], key=lambda x: x % 2)
    # Keys: 1->1, 2->0, 1->1, 3->1, 2->0
    # Sorted by key: [2, 2, 1, 1, 3]
    assert list(skl) == [2, 2, 1, 1, 3]
    skl.discard(2)  # Should remove one 2 (first occurrence)
    assert list(skl) == [2, 1, 1, 3]
    assert len(skl) == 4


def test_discard_with_complex_key_function():
    """Test discard with a key function that creates multiple groups."""
    skl = SortedKeyList([1, 2, 3, 4, 5, 6], key=lambda x: x // 2)
    # Keys: 1->0, 2->1, 3->1, 4->2, 5->2, 6->3
    # Sorted by key: [1, 2, 3, 4, 5, 6]
    assert list(skl) == [1, 2, 3, 4, 5, 6]
    skl.discard(3)  # From group with key=1
    assert list(skl) == [1, 2, 4, 5, 6]
    assert 3 not in skl


def test_discard_with_negative_values():
    """Test discard with negative values and key function."""
    skl = SortedKeyList([-5, -3, -1, 0, 2, 4], key=abs)
    # Keys: -5->5, -3->3, -1->1, 0->0, 2->2, 4->4
    # Sorted by key: [-1, 0, 2, 4, -3, -5]
    assert list(skl) == [-1, 0, 2, 4, -3, -5]
    skl.discard(0)
    assert list(skl) == [-1, 2, 4, -3, -5]
    assert 0 not in skl