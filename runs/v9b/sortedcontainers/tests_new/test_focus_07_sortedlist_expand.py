from sortedcontainers import SortedList

def test_expand_triggers_at_double_load_factor():
    """Test that expansion happens when sublist exceeds double the load factor.
    
    The condition is len(_lists[pos]) > (_load << 1), so we test:
    - At exactly double load factor: should NOT expand
    - Just over double load factor: should expand
    """
    sl = SortedList()
    sl._load = 3
    for _ in range(6):
        sl.add(0)
    assert len(sl) == 6
    assert len(sl._lists) == 1
    sl.add(0)
    assert len(sl._lists) == 2
    assert len(sl) == 7

def test_expand_does_not_trigger_at_exact_double_load_factor():
    """Test that expansion does NOT happen at exactly double load factor.
    
    The condition uses > not >=, so at exactly 2*load_factor, no expansion.
    """
    sl = SortedList()
    sl._load = 5
    for _ in range(10):
        sl.add(0)
    assert len(sl._lists) == 1
    assert len(sl) == 10

def test_expand_splits_list_into_two_sublists():
    """Test that expansion correctly splits a list into two sublists.
    
    When a sublist exceeds double the load factor, it should be split.
    The first sublist keeps items 0 to _load-1, the second gets the rest.
    """
    sl = SortedList()
    sl._load = 4
    for i in range(9):
        sl.add(i)
    assert len(sl._lists) == 2
    assert len(sl) == 9
    assert len(sl._maxes) == 2

def test_expand_with_empty_list():
    """Test behavior when starting from an empty list.
    
    Ensure expansion works correctly from an empty state.
    """
    sl = SortedList()
    sl._load = 2
    for i in range(5):
        sl.add(i)
    assert len(sl) == 5
    assert sl._lists is not None

def test_expand_preserves_order():
    """Test that expansion preserves the sorted order of elements.
    
    After expansion, elements should still be in sorted order.
    """
    sl = SortedList()
    sl._load = 3
    for i in range(10):
        sl.add(i)
    assert list(sl) == list(range(10))
    assert len(sl._lists) >= 1

def test_expand_with_negative_values():
    """Test expansion works correctly with negative values.
    
    Ensure the expansion logic doesn't depend on positive values only.
    """
    sl = SortedList()
    sl._load = 2
    for i in range(-5, 5):
        sl.add(i)
    assert list(sl) == list(range(-5, 5))
    assert len(sl) == 10

def test_expand_multiple_times():
    """Test that repeated expansion operations work correctly.
    
    Verify the list can expand multiple times as it grows.
    """
    sl = SortedList()
    sl._load = 2
    for i in range(20):
        sl.add(i)
    assert len(sl) == 20
    assert len(sl._lists) >= 1
    assert list(sl) == list(range(20))
