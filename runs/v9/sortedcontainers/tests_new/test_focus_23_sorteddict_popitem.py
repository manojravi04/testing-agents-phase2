import pytest
from sortedcontainers import SortedDict


def test_popitem_empty_dict_raises_keyerror():
    """Empty dict should raise KeyError as documented."""
    sd = SortedDict()
    with pytest.raises(KeyError, match='popitem\(\): dictionary is empty'):
        sd.popitem()


def test_popitem_default_index_returns_last_item():
    """Default index -1 should return the last item in sorted order."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    # Sorted order is a, b, c; last item is ('c', 3)
    result = sd.popitem()
    assert result == ('c', 3)
    # After removing last item, dict should have a, b
    assert len(sd) == 2
    assert list(sd.keys()) == ['a', 'b']


def test_popitem_index_0_returns_first_item():
    """Index 0 should return the first item in sorted order."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    # Sorted order is a, b, c; first item is ('a', 1)
    result = sd.popitem(0)
    assert result == ('a', 1)
    # After removing first item, dict should have b, c
    assert len(sd) == 2
    assert list(sd.keys()) == ['b', 'c']


def test_popitem_index_1_returns_second_item():
    """Index 1 should return the second item in sorted order."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    # Sorted order is a, b, c; second item is ('b', 2)
    result = sd.popitem(1)
    assert result == ('b', 2)
    # After removing second item, dict should have a, c
    assert len(sd) == 2
    assert list(sd.keys()) == ['a', 'c']


def test_popitem_out_of_range_raises_indexerror():
    """Index out of range should raise IndexError as documented."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    with pytest.raises(IndexError, match='list index out of range'):
        sd.popitem(100)


def test_popitem_negative_index_in_range():
    """Negative index -2 should work and return second-to-last item."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
    # Sorted order is a, b, c; -2 from end is 'b'
    result = sd.popitem(-2)
    assert result == ('b', 2)
    assert len(sd) == 2
    assert list(sd.keys()) == ['a', 'c']


def test_popitem_multiple_calls():
    """Multiple popitem calls should work correctly and maintain sorted order."""
    sd = SortedDict({'a': 1, 'b': 2, 'c': 3, 'd': 4})
    # Pop last (d), then first (a), then remaining last (c)
    result1 = sd.popitem()
    assert result1 == ('d', 4)
    result2 = sd.popitem(0)
    assert result2 == ('a', 1)
    result3 = sd.popitem()
    assert result3 == ('c', 3)
    # Only 'b' should remain
    assert len(sd) == 1
    assert list(sd.keys()) == ['b']
    assert sd['b'] == 2


def test_popitem_index_1_on_two_item_dict():
    """Index 1 on a two-item dict should return the second item."""
    sd = SortedDict({'a': 1, 'b': 2})
    # Sorted order is a, b; second item is ('b', 2)
    result = sd.popitem(1)
    assert result == ('b', 2)
    assert len(sd) == 1
    assert list(sd.keys()) == ['a']
    assert sd['a'] == 1


def test_popitem_index_0_on_two_item_dict():
    """Index 0 on a two-item dict should return the first item."""
    sd = SortedDict({'a': 1, 'b': 2})
    # Sorted order is a, b; first item is ('a', 1)
    result = sd.popitem(0)
    assert result == ('a', 1)
    assert len(sd) == 1
    assert list(sd.keys()) == ['b']
    assert sd['b'] == 2


def test_popitem_index_minus1_on_two_item_dict():
    """Index -1 on a two-item dict should return the last item."""
    sd = SortedDict({'a': 1, 'b': 2})
    # Sorted order is a, b; last item is ('b', 2)
    result = sd.popitem(-1)
    assert result == ('b', 2)
    assert len(sd) == 1
    assert list(sd.keys()) == ['a']
    assert sd['a'] == 1


def test_popitem_with_numeric_keys():
    """popitem should work with numeric keys in sorted order."""
    sd = SortedDict({3: 'three', 1: 'one', 2: 'two'})
    # Sorted order is 1, 2, 3
    result = sd.popitem()
    assert result == (3, 'three')
    assert len(sd) == 2
    assert list(sd.keys()) == [1, 2]


def test_popitem_preserves_remaining_items():
    """After popitem, remaining items should be in correct sorted order."""
    sd = SortedDict({'apple': 1, 'banana': 2, 'cherry': 3, 'date': 4})
    # Pop last (date), then first (apple)
    sd.popitem()
    sd.popitem(0)
    # Remaining should be banana, cherry in sorted order
    assert list(sd.keys()) == ['banana', 'cherry']
    assert sd['banana'] == 2
    assert sd['cherry'] == 3