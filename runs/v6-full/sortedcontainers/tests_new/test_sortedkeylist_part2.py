"""Tests for SortedKeyList bugs.

# line 2046: reached by remove with multiple sublists; documented result: should traverse all sublists
# line 2047: reached by remove with multiple sublists; documented result: should increment pos by 1
# line 2081: reached by _delete with len_keys_pos at threshold; documented result: should merge sublists
# line 2226: reached by irange_key with exclusive max; documented result: should not increment max_pos
"""

import pytest
from sortedcontainers.sortedlist import SortedKeyList


class TestRemoveWithMultipleSublists:
    """Test remove traverses all sublists correctly."""


    def test_remove_with_negate_key(self):
        """SortedKeyList.remove should find value with negate key."""
        slt = SortedKeyList(range(100), key=lambda x: -x)
        slt.add(50)
        assert 50 in slt
        slt.remove(50)
        assert 50 not in slt


















