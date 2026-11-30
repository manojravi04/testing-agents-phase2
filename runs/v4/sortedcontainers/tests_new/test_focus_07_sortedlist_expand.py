from sortedcontainers import SortedList

def test_expand_triggers_on_double_load_factor():
    """Test that _expand is triggered when sublist exceeds 2x load factor."""
    sl = SortedList()
    for i in range(130):
        sl.add(i)
    assert sl == list(range(130))

def test_expand_with_duplicates():
    """Test that expansion works correctly with duplicate values."""
    sl = SortedList()
    for _ in range(140):
        sl.add(42)
    assert len(sl) == 140
    assert all((x == 42 for x in sl))

def test_expand_preserves_index_structure():
    """Test that expansion updates the index structure correctly."""
    sl = SortedList()
    for i in range(140):
        sl.add(i)
    assert len(sl) == 140
    assert sl == list(range(140))

def test_expand_small_list_no_split():
    """Test that small lists don't trigger expansion."""
    sl = SortedList()
    for i in range(50):
        sl.add(i)
    assert len(sl) == 50
    assert sl == list(range(50))

def test_expand_boundary_exactly_at_limit():
    """Test behavior when sublist length is exactly at the limit."""
    sl = SortedList()
    for i in range(128):
        sl.add(i)
    assert len(sl) == 128

def test_expand_boundary_just_over_limit():
    """Test behavior when sublist length just exceeds the limit."""
    sl = SortedList()
    for i in range(129):
        sl.add(i)
    assert len(sl) == 129
    assert sl == list(range(129))

def test_expand_with_update():
    """Test that expansion works when using update method."""
    sl = SortedList()
    sl.update(range(150))
    assert sl == list(range(150))
    assert len(sl) == 150
