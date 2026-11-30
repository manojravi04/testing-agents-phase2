from operator import neg
from sortedcontainers import SortedKeyList


def test_discard_existing_value_simple():
    """Test discarding an existing value from a simple list."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    assert len(skl) == 5
    skl.discard(3)
    assert len(skl) == 4
    assert 3 not in skl
    assert list(skl) == [1, 2, 4, 5]


def test_discard_nonexistent_value():
    """Test discarding a value that does not exist - should do nothing."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    assert len(skl) == 5
    skl.discard(10)
    assert len(skl) == 5
    assert 10 not in skl
    assert list(skl) == [1, 2, 3, 4, 5]


def test_discard_with_key_function():
    """Test discarding with a key function (from documentation example)."""
    skl = SortedKeyList([5, 4, 3, 2, 1], key=neg)
    # With key=neg, values are sorted by negated values: -5, -4, -3, -2, -1
    # But stored as: [5, 4, 3, 2, 1]
    assert len(skl) == 5
    skl.discard(1)  # Should remove value 1 (key = -1)
    assert len(skl) == 4
    assert 1 not in skl
    assert 2 in skl
    assert list(skl) == [5, 4, 3, 2]


def test_discard_multiple_values():
    """Test discarding multiple values sequentially."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    assert len(skl) == 5
    skl.discard(1)
    assert len(skl) == 4
    skl.discard(3)
    assert len(skl) == 3
    assert 1 not in skl
    assert 3 not in skl
    assert 2 in skl
    assert 4 in skl
    assert 5 in skl


def test_discard_empty_list():
    """Test discarding from an empty list."""
    skl = SortedKeyList()
    assert len(skl) == 0
    assert skl._maxes == []
    skl.discard(1)
    assert len(skl) == 0
    assert skl._maxes == []


def test_discard_single_element():
    """Test discarding the only element."""
    skl = SortedKeyList([42])
    assert len(skl) == 1
    assert list(skl) == [42]
    skl.discard(42)
    assert len(skl) == 0
    assert list(skl) == []


def test_discard_with_duplicates():
    """Test discarding one of multiple duplicate values."""
    skl = SortedKeyList([1, 1, 1, 2, 3])
    assert len(skl) == 5
    assert skl.count(1) == 3
    skl.discard(1)
    assert len(skl) == 4
    assert skl.count(1) == 2  # One 1 should remain
    assert 1 in skl


def test_discard_from_middle_of_list():
    """Test discarding a value from the middle of a sorted list."""
    skl = SortedKeyList([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    assert len(skl) == 10
    skl.discard(5)
    assert len(skl) == 9
    assert 5 not in skl
    assert list(skl) == [1, 2, 3, 4, 6, 7, 8, 9, 10]


def test_discard_first_value():
    """Test discarding the first (smallest) value."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    assert len(skl) == 5
    skl.discard(1)
    assert len(skl) == 4
    assert list(skl) == [2, 3, 4, 5]


def test_discard_last_value():
    """Test discarding the last (largest) value."""
    skl = SortedKeyList([1, 2, 3, 4, 5])
    assert len(skl) == 5
    skl.discard(5)
    assert len(skl) == 4
    assert list(skl) == [1, 2, 3, 4]


def test_discard_with_large_list():
    """Test discarding from a larger list to exercise internal structure."""
    skl = SortedKeyList(range(100))
    assert len(skl) == 100
    # Discard a value in the middle
    skl.discard(50)
    assert len(skl) == 99
    assert 50 not in skl
    # Discard another value
    skl.discard(75)
    assert len(skl) == 98
    assert 75 not in skl


def test_discard_preserves_order():
    """Test that discard maintains sorted order."""
    skl = SortedKeyList([10, 20, 30, 40, 50])
    assert len(skl) == 5
    skl.discard(30)
    assert list(skl) == [10, 20, 40, 50]
    assert list(skl) == sorted(list(skl))


def test_discard_with_key_function_multiple():
    """Test discarding multiple values with key function."""
    skl = SortedKeyList([5, 4, 3, 2, 1], key=neg)
    assert len(skl) == 5
    # Discard 1 (key=-1) and 3 (key=-3)
    skl.discard(1)
    skl.discard(3)
    assert len(skl) == 3
    assert 1 not in skl
    assert 3 not in skl
    assert 2 in skl
    assert 4 in skl
    assert 5 in skl
    # Order should be maintained by key function
    assert list(skl) == [5, 4, 2]  # neg values: -5, -4, -2