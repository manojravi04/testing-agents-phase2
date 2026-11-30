from sortedcontainers import SortedList


def test_expand_triggers_on_double_load():
    """Test that expansion happens when list length exceeds double the load factor."""
    # Default load factor is 32, so double is 64
    # Create a list with enough elements to trigger expansion
    sl = SortedList(range(100))
    # At this point, if expansion logic is working, the list should be split
    # The index should be properly maintained
    assert len(sl) == 100
    assert sl[0] == 0
    assert sl[-1] == 99


def test_expand_maintains_index_after_additions():
    """Test that index is correctly updated after additions that trigger expansion."""
    sl = SortedList()
    # Add elements one by one to trigger expansion at different points
    for i in range(100):
        sl.add(i)
    # After many additions, if expansion occurred, index should still be valid
    assert sl[50] == 50
    assert sl[99] == 99
    assert sl[0] == 0


def test_expand_empty_list_no_error():
    """Test that operations on empty list don't cause issues."""
    sl = SortedList()
    # Empty list should handle operations gracefully
    assert len(sl) == 0
    assert sl[0:0] == []


def test_expand_single_element():
    """Test expansion behavior with single element."""
    sl = SortedList()
    sl.add(5)
    # Single element list shouldn't trigger expansion
    assert len(sl) == 1
    assert sl[0] == 5


def test_expand_two_elements():
    """Test expansion behavior with two elements."""
    sl = SortedList()
    sl.add(1)
    sl.add(2)
    # Two elements shouldn't trigger expansion
    assert len(sl) == 2
    assert sl[0] == 1
    assert sl[1] == 2


def test_expand_after_removal():
    """Test that removal maintains correct state after potential expansion."""
    sl = SortedList(range(100))
    # Remove some elements
    sl.pop(0)
    sl.pop(-1)
    # List should still be sorted
    assert sl[0] == 1
    assert sl[-1] == 98
    assert len(sl) == 98


def test_expand_with_duplicates():
    """Test expansion behavior when duplicates are added."""
    sl = SortedList()
    # Add many duplicates of the same value
    for _ in range(50):
        sl.add(5)
    # All 50 instances of 5 should be present
    assert sl.count(5) == 50
    assert len(sl) == 50


def test_expand_index_consistency_after_many_ops():
    """Test that index remains consistent after many operations."""
    sl = SortedList()
    # Add many elements
    for i in range(200):
        sl.add(i)
    # Verify sorting is maintained
    for i in range(len(sl) - 1):
        assert sl[i] <= sl[i + 1]
    # Verify specific indices
    assert sl[100] == 100
    assert sl[199] == 199
    # Remove some and verify
    sl.pop(0)
    assert sl[0] == 1
    assert sl[100] == 100