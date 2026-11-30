# Bug detection plan for SortedSet:
# line 523 (difference_update): if (4 * len(values)) > len(_set):
#   Test boundary: when 4*len(values) == len(_set), should rebuild or add individually?
#   The bug is likely that the condition uses > instead of >=
# line 683 (update): if (4 * len(values)) > len(_set):
#   Same pattern - test boundary case

from sortedcontainers.sortedset import SortedSet


def test_difference_update_small_values():
    """
    Test difference_update with small values - should add individually.
    This tests the condition at line 523 when 4*len(values) < len(_set).
    """
    ss = SortedSet(range(100))
    values = {1, 2, 3}
    ss.difference_update(values)
    assert len(ss) == 97
    assert 1 not in ss
    assert 2 not in ss
    assert 3 not in ss




def test_difference_update_exact_threshold():
    """
    Test difference_update at exact threshold: 4*len(values) == len(_set).
    When len(_set) = 100 and len(values) = 25, the condition
    (4 * 25) > 100 is False, so it should add individually.
    """
    ss = SortedSet(range(100))
    values = set(range(0, 25))
    ss.difference_update(values)
    assert len(ss) == 75
    assert all(x in ss for x in range(25, 100))
    assert all(x not in ss for x in range(0, 25))


def test_update_small_values():
    """
    Test update with small values - should add individually.
    This tests the condition at line 683 when 4*len(values) < len(_set).
    """
    ss = SortedSet(range(100))
    values = {100, 101, 102}
    ss.update(values)
    assert len(ss) == 103
    assert 100 in ss
    assert 101 in ss
    assert 102 in ss


def test_update_large_values():
    """
    Test update with large values - should rebuild.
    This tests the condition at line 683 when 4*len(values) > len(_set).
    """
    ss = SortedSet(range(100))
    values = set(range(100, 130))  # 4*30 = 120 > 100, should rebuild
    ss.update(values)
    assert len(ss) == 130
    assert 100 in ss
    assert 129 in ss


def test_update_exact_threshold():
    """
    Test update at exact threshold: 4*len(values) == len(_set).
    When len(_set) = 100 and len(values) = 25, the condition
    (4 * 25) > 100 is False.
    """
    ss = SortedSet(range(100))
    values = set(range(100, 125))
    ss.update(values)
    assert len(ss) == 125
    assert all(x in ss for x in range(0, 100))
    assert all(x in ss for x in range(100, 125))




def test_update_just_above_threshold():
    """
    Test update just above threshold: 4*len(values) > len(_set).
    When len(_set) = 100 and len(values) = 26, the condition
    (4 * 26) = 104 > 100, so it should rebuild.
    """
    ss = SortedSet(range(100))
    values = set(range(100, 126))
    ss.update(values)
    assert len(ss) == 126
    assert all(x in ss for x in range(0, 100))
    assert all(x in ss for x in range(100, 126))




def test_update_just_below_threshold():
    """
    Test update just below threshold: 4*len(values) < len(_set).
    When len(_set) = 100 and len(values) = 24, the condition
    (4 * 24) = 96 < 100, so it should add individually.
    """
    ss = SortedSet(range(100))
    values = set(range(100, 124))
    ss.update(values)
    assert len(ss) == 124
    assert all(x in ss for x in range(0, 100))
    assert all(x in ss for x in range(100, 124))


def test_difference_update_one_value():
    """
    Test difference_update with one value.
    4 * 1 = 4 < 100, should add individually.
    """
    ss = SortedSet(range(100))
    ss.difference_update({50})
    assert len(ss) == 99
    assert 50 not in ss


def test_update_one_value():
    """
    Test update with one value.
    4 * 1 = 4 < 100, should add individually.
    """
    ss = SortedSet(range(100))
    ss.update({150})
    assert len(ss) == 101
    assert 150 in ss












