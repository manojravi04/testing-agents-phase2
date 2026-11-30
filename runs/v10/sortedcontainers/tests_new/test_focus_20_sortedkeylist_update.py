from sortedcontainers import SortedKeyList
from operator import neg, itemgetter


def test_update_empty_list():
    """Update with empty iterable on empty list."""
    skl = SortedKeyList(key=neg)
    skl.update([])
    assert list(skl) == []
    assert skl._len == 0


def test_update_empty_list_with_values():
    """Update empty list with values - should add directly."""
    skl = SortedKeyList(key=neg)
    skl.update([3, 1, 2])
    # With key=neg, 3->-3, 1->-1, 2->-2, sorted: -3, -2, -1 -> [3, 2, 1]
    assert list(skl) == [3, 2, 1]
    assert skl._len == 3


def test_update_small_existing_large_new_triggers_rebuild():
    """Update when new values * 4 >= existing len triggers rebuild."""
    skl = SortedKeyList(key=neg)
    skl.add(1)
    # skl._len = 1, need len(values) * 4 >= 1 to trigger rebuild
    # len(values) = 1: 1 * 4 = 4 >= 1 -> rebuild
    skl.update([2, 3])
    # After rebuild with key=neg: 2->-2, 3->-3, 1->-1
    # sorted by neg: -3, -2, -1 -> [3, 2, 1]
    assert list(skl) == [3, 2, 1]
    assert skl._len == 3


def test_update_small_existing_small_new_no_rebuild():
    """Update when new values * 4 < existing len does NOT trigger rebuild."""
    skl = SortedKeyList(key=neg)
    # Add many values first
    for i in range(20):
        skl.add(i)
    # skl._len = 20, need len(values) * 4 >= 20 to trigger rebuild
    # len(values) = 3: 3 * 4 = 12 < 20 -> no rebuild
    skl.update([100, 200, 300])
    # With key=neg: 100->-100, 200->-200, 300->-300
    # Existing sorted by neg: [19, 18, ..., 0] (neg: -19, -18, ..., 0)
    # New sorted by neg: [300, 200, 100] (neg: -300, -200, -100)
    # Combined sorted: [300, 200, 100, 19, 18, ..., 0]
    result = list(skl)
    assert result == [300, 200, 100] + list(range(19, -1, -1))
    assert skl._len == 23


def test_update_boundary_at_threshold():
    """Update exactly at the rebuild threshold."""
    skl = SortedKeyList(key=neg)
    # Add enough values so _len = 12
    for i in range(12):
        skl.add(i)
    # Need len(values) * 4 >= 12 to trigger rebuild
    # len(values) = 3: 3 * 4 = 12 >= 12 -> rebuild triggers
    skl.update([100, 200, 300])
    # After rebuild with key=neg: all sorted by neg
    # [100, 200, 300] neg -> -100, -200, -300
    # Existing [11, 10, ..., 0] neg -> -11, -10, ..., 0
    # Combined sorted: [300, 200, 100, 11, 10, ..., 0]
    result = list(skl)
    assert result == [300, 200, 100] + list(range(11, -1, -1))
    assert skl._len == 15


def test_update_just_above_threshold():
    """Update just above the rebuild threshold."""
    skl = SortedKeyList(key=neg)
    # Add enough values so _len = 13
    for i in range(13):
        skl.add(i)
    # Need len(values) * 4 >= 13 to trigger rebuild
    # len(values) = 3: 3 * 4 = 12 < 13 -> no rebuild
    skl.update([100, 200, 300])
    # No rebuild, values added individually
    result = list(skl)
    # Existing [12, 11, ..., 0] neg -> -12, -11, ..., 0
    # New [100, 200, 300] neg -> -100, -200, -300
    # Combined sorted: [300, 200, 100, 12, 11, ..., 0]
    assert result == [300, 200, 100] + list(range(12, -1, -1))
    assert skl._len == 16


def test_update_just_below_threshold():
    """Update just below the rebuild threshold."""
    skl = SortedKeyList(key=neg)
    # Add enough values so _len = 12
    for i in range(12):
        skl.add(i)
    # Need len(values) * 4 >= 12 to trigger rebuild
    # len(values) = 2: 2 * 4 = 8 < 12 -> no rebuild
    skl.update([100, 200])
    # No rebuild, values added individually
    result = list(skl)
    # Existing [11, 10, ..., 0] neg -> -11, -10, ..., 0
    # New [100, 200] neg -> -100, -200
    # Combined sorted: [200, 100, 11, 10, ..., 0]
    assert result == [200, 100] + list(range(11, -1, -1))
    assert skl._len == 14


def test_update_with_duplicates():
    """Update preserves duplicates in sorted order."""
    skl = SortedKeyList(key=neg)
    skl.update([1, 1, 2, 2, 2])
    # With key=neg: 1->-1, 2->-2
    # sorted: -2, -2, -2, -1, -1 -> [2, 2, 2, 1, 1]
    assert list(skl) == [2, 2, 2, 1, 1]
    assert skl._len == 5


def test_update_consistency_after_rebuild():
    """Verify list is correctly sorted after rebuild."""
    skl = SortedKeyList(key=neg)
    # Start with some values
    for i in range(5):
        skl.add(i)
    # Update with enough to trigger rebuild
    # _len = 5, need len(values) * 4 >= 5
    # len(values) = 2: 2 * 4 = 8 >= 5 -> rebuild
    skl.update([10, 20])
    # After rebuild, all values sorted by neg
    # [0, 1, 2, 3, 4] neg -> 0, -1, -2, -3, -4
    # [10, 20] neg -> -10, -20
    # Combined sorted: [20, 10, 4, 3, 2, 1, 0]
    result = list(skl)
    assert result == [20, 10, 4, 3, 2, 1, 0]
    assert skl._len == 7