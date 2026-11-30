import pytest
from sortedcontainers import SortedList

def test_islice_stop_beyond_length():
    """Test islice when stop is beyond list length."""
    sl = SortedList('abcdefghij')
    result = list(sl.islice(0, 15))
    assert result == ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']

def test_islice_reverse_order():
    """Test islice with reverse=True - documented behavior."""
    sl = SortedList('abcdefghij')
    result = list(sl.islice(2, 6, reverse=True))
    assert result == ['f', 'e', 'd', 'c']

def test_islice_single_element():
    """Test islice with a single element - boundary case."""
    sl = SortedList('abcdefghij')
    result = list(sl.islice(5, 6))
    assert result == ['f']

def test_islice_default_reverse():
    """Test islice with default reverse=False."""
    sl = SortedList('abcdefghij')
    result = list(sl.islice(2, 6))
    assert result == ['c', 'd', 'e', 'f']
