from sortedcontainers import SortedKeyList


def test_expand_triggers_above_double_load():
    """Test that _expand triggers when sublist length exceeds 2 * load."""
    slt = SortedKeyList(key=lambda x: x)
    slt._reset(load=3)
    # Add 7 items: 7 > 2*3 = 6, should trigger expand
    for i in range(7):
        slt.add(i)
    # After expansion, we should have multiple sublists
    assert len(slt._lists) > 1


def test_expand_boundary_at_double_load():
    """Test that _expand does NOT trigger when sublist length equals 2 * load."""
    slt = SortedKeyList(key=lambda x: x)
    slt._reset(load=3)
    # Add 6 items: 6 == 2*3, should NOT trigger expand
    for i in range(6):
        slt.add(i)
    # Should still have single sublist
    assert len(slt._lists) == 1


def test_expand_boundary_below_double_load():
    """Test that _expand does NOT trigger when sublist length is below 2 * load."""
    slt = SortedKeyList(key=lambda x: x)
    slt._reset(load=3)
    # Add 5 items: 5 < 2*3 = 6, should NOT trigger expand
    for i in range(5):
        slt.add(i)
    # Should still have single sublist
    assert len(slt._lists) == 1


def test_expand_with_key_function():
    """Test _expand works correctly with a key function."""
    slt = SortedKeyList(key=lambda x: x % 2)
    slt._reset(load=2)
    # Add 5 items to trigger expansion (5 > 2*2 = 4)
    for i in range(5):
        slt.add(i)
    # Verify items are sorted by key
    keys = [x % 2 for x in slt]
    assert keys == sorted(keys)


def test_expand_multiple_times():
    """Test that _expand can be triggered multiple times."""
    slt = SortedKeyList(key=lambda x: x)
    slt._reset(load=2)
    # Add items to trigger first expansion
    for i in range(5):
        slt.add(i)
    # Add more items to potentially trigger another expansion
    for i in range(5, 15):
        slt.add(i)
    # Should have multiple sublists after multiple expansions
    assert len(slt._lists) >= 2


def test_expand_with_empty_list():
    """Test behavior starting from empty list."""
    slt = SortedKeyList(key=lambda x: x)
    slt._reset(load=10)
    # Start empty, add items to trigger expand
    for i in range(25):
        slt.add(i)
    # Should have multiple sublists after expansion
    assert len(slt._lists) > 1


def test_expand_with_non_integer_keys():
    """Test _expand works with non-integer keys."""
    slt = SortedKeyList(key=lambda x: x.lower())
    slt._reset(load=2)
    # Add items with string keys to trigger expansion
    for i in range(5):
        slt.add(f"item{i}")
    # Verify items are sorted by key
    keys = [x.lower() for x in slt]
    assert keys == sorted(keys)


def test_expand_after_reset():
    """Test that _expand works after resetting the list."""
    slt = SortedKeyList(key=lambda x: x)
    slt._reset(load=2)
    # Add items
    for i in range(10):
        slt.add(i)
    # Reset with new load factor
    slt._reset(load=1)
    # Add items to trigger expansion with new load
    for i in range(10, 25):
        slt.add(i)
    # Should have multiple sublists
    assert len(slt._lists) > 1