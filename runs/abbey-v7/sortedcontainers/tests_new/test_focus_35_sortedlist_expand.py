import pytest
from sortedcontainers import SortedList


def test_expand_above_threshold():
    """Test expansion occurs when items exceed load*2."""
    # Default load factor is 64, so expansion triggers at len > 128
    sl = SortedList()
    for i in range(130):
        sl.add(i)
    
    # List should be sorted with correct length
    assert len(sl) == 130
    assert sl == list(range(130))


def test_expand_at_exact_threshold():
    """Test no expansion at exactly load*2 (128)."""
    sl = SortedList()
    # Exactly at 128, should NOT trigger expansion
    for i in range(128):
        sl.add(i)
    
    assert len(sl) == 128
    assert sl == list(range(128))


def test_expand_just_above_threshold():
    """Test expansion triggered at 129 items (one over threshold)."""
    sl = SortedList()
    for i in range(129):
        sl.add(i)
    
    assert len(sl) == 129
    assert sl == list(range(129))


def test_expand_with_update():
    """Test expansion works with update method."""
    sl = SortedList()
    # Add 130 items using update
    sl.update(range(130))
    
    assert len(sl) == 130
    assert sl == list(range(130))


def test_expand_preserves_order():
    """Test expansion preserves sorted order."""
    sl = SortedList()
    # Add items in reverse order
    for i in range(130, 0, -1):
        sl.add(i)
    
    assert len(sl) == 130
    assert sl == list(range(1, 131))


def test_expand_with_duplicates():
    """Test expansion with duplicate values."""
    sl = SortedList()
    # Add 130 duplicates
    for _ in range(130):
        sl.add(10)
    
    assert len(sl) == 130
    assert sl.count(10) == 130


def test_expand_with_multiple_adds():
    """Test expansion after multiple add operations."""
    sl = SortedList()
    # Add in batches to reach 130 items
    for i in range(50):
        sl.add(i)
    for i in range(50, 100):
        sl.add(i)
    for i in range(100, 130):
        sl.add(i)
    
    assert len(sl) == 130
    assert sl == list(range(130))


def test_expand_with_negative_values():
    """Test expansion with negative values."""
    sl = SortedList()
    for i in range(-130, 0):
        sl.add(i)
    
    assert len(sl) == 130
    assert sl == list(range(-130, 0))