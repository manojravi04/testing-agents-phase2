# line 1415: reached by index(value, start=-1); documented: negative start should convert to positive index via += _len
# line 1417: reached by index when start < 0 after adjustment; documented: start should be clamped to 0
# line 1441: reached by index when value found; documented: stop is decremented by 1 before checking
# line 1414: reached by index when start < 0; documented: negative start should be converted to positive

from sortedcontainers import SortedList






def test_index_negative_stop_converts_correctly():
    """
    Test that negative stop index is correctly converted to positive.
    For stop = -1 with 5 elements, should convert to 4 (second-to-last for exclusive range).
    """
    sl = SortedList([0, 1, 2, 3, 4])
    # stop = -1 should become stop = 4
    result = sl.index(3, stop=-1)
    assert result == 3










def test_index_first_element_with_negative_start():
    """
    Test that index(0, start=-1) works correctly when 0 is at the end.
    """
    sl = SortedList([0, 1, 2, 3, 4])
    # start=-1 means start at index 4, but 0 is at index 0
    try:
        sl.index(0, start=-1)
        assert False, "Should have raised ValueError"
    except ValueError:
        pass




