from sortedcontainers import SortedKeyList
from operator import neg, itemgetter


def test_update_single_value():
    """Update with a single value on empty list."""
    skl = SortedKeyList(key=neg)
    skl.update([42])
    # With key=neg: 42->-42, sorted: -42 -> [42]
    assert list(skl) == [42]
    assert skl._len == 1


def test_update_with_duplicates():
    """Update with duplicate values."""
    skl = SortedKeyList(key=neg)
    skl.update([5, 5, 5])
    # With key=neg: all 5->-5, sorted: -5, -5, -5 -> [5, 5, 5]
    assert list(skl) == [5, 5, 5]
    assert skl._len == 3


def test_update_after_clear():
    """Update after clearing the list."""
    skl = SortedKeyList(key=neg)
    skl.add(10)
    skl.add(20)
    skl.clear()
    # After clear: _len = 0, _lists = []
    # Need len(values) * 4 >= 0 to trigger rebuild
    # len(values) = 2: 2 * 4 = 8 >= 0 -> rebuild triggers
    skl.update([1, 2])
    # After rebuild with key=neg: 1->-1, 2->-2
    # sorted by neg: -2, -1 -> [2, 1]
    assert list(skl) == [2, 1]
    assert skl._len == 2


def test_update_with_large_iterable():
    """Update with a large iterable that triggers rebuild."""
    skl = SortedKeyList(key=neg)
    # Add a few values first
    skl.add(1)
    skl.add(2)
    # _len = 2, need len(values) * 4 >= 2 to trigger rebuild
    # len(values) = 100: 100 * 4 = 400 >= 2 -> rebuild
    skl.update(range(100, 200))
    # After rebuild: all values sorted by neg
    # range(100, 200) neg -> -100 to -199
    # Existing [1, 2] neg -> -1, -2
    # Combined sorted: [199, 198, ..., 100, 2, 1]
    result = list(skl)
    assert result == list(range(199, 99, -1)) + [2, 1]
    assert skl._len == 102


def test_update_with_zero_length_key():
    """Update with values that have zero as key result."""
    skl = SortedKeyList(key=itemgetter(1))
    skl.update([(1, 0), (2, 0), (3, 0)])
    # With key=itemgetter(1): all have key=0
    # sorted by 0: [1, 2, 3] (stable sort preserves order)
    assert list(skl) == [(1, 0), (2, 0), (3, 0)]
    assert skl._len == 3


def test_update_multiple_times():
    """Update multiple times in sequence."""
    skl = SortedKeyList(key=neg)
    skl.update([10])
    skl.update([20])
    skl.update([30])
    # All sorted by neg: 30->-30, 20->-20, 10->-10
    # sorted: -30, -20, -10 -> [30, 20, 10]
    assert list(skl) == [30, 20, 10]
    assert skl._len == 3


def test_update_with_generator():
    """Update with a generator (not a list)."""
    def gen():
        for i in [5, 1, 3]:
            yield i
    skl = SortedKeyList(key=neg)
    skl.update(gen())
    # With key=neg: 5->-5, 1->-1, 3->-3
    # sorted: -5, -3, -1 -> [5, 3, 1]
    assert list(skl) == [5, 3, 1]
    assert skl._len == 3


def test_update_preserves_key_attribute():
    """Update preserves the key attribute of the list."""
    skl = SortedKeyList(key=neg)
    original_key = skl.key
    skl.update([1, 2, 3])
    assert skl.key is original_key
    assert list(skl) == [3, 2, 1]
    assert skl._len == 3