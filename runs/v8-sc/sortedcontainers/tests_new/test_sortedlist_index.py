"""Tests for SortedList.index method to detect bugs in the implementation.

Bugs to detect:
- line 1415: `start -= _len` should be `start += _len` (reached when start < 0)
- line 1416: `if start < 0:` should be `if start <= 0:` 
- line 1417: `start = 0` should be `start = 1` (reached when start < 0)
- line 1421: `if stop < 0:` should be `if stop <= 0:`
"""
import pytest
from sortedcontainers.sortedlist import SortedList




class TestIndexNegativeStop:
    """Test negative stop index handling."""
    
    def test_negative_stop_one(self):
        """Test that stop=-1 works correctly (should map to second-to-last position).
        
        From documentation: "Negative indices are supported."
        """
        sl = SortedList(['a', 'b', 'c', 'd', 'e'])
        # stop=-1 should map to index 3 (second-to-last)
        assert sl.index('d', stop=-1) == 3
    
    def test_negative_stop_zero(self):
        """Test that stop=0 works correctly.
        
        From documentation: "Negative indices are supported."
        """
        sl = SortedList(['a', 'b', 'c', 'd', 'e'])
        # stop=0 should map to index 0
        assert sl.index('a', stop=0) == 0










class TestIndexNegativeIndicesEdgeCases:
    """Test edge cases for negative indices."""
    
    
    def test_negative_stop_beyond_list(self):
        """Test that stop beyond negative range is handled correctly.
        
        From documentation: "Negative indices are supported."
        """
        sl = SortedList(['a', 'b', 'c', 'd', 'e'])
        # stop=-5 should map to index 0 (since -5 + 5 = 0)
        assert sl.index('a', stop=-5) == 0
    
    def test_negative_start_and_stop(self):
        """Test that negative start and stop work together correctly.
        
        From documentation: "Negative indices are supported."
        """
        sl = SortedList(['a', 'b', 'c', 'd', 'e'])
        # start=-2 maps to index 3, stop=-1 maps to index 4
        assert sl.index('e', start=-2, stop=-1) == 4
