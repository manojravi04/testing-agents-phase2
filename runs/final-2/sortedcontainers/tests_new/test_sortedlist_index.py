# Test plan from static analysis:
# line 1415: start -= _len reached by index() with negative start; documented: negative indices supported, should add _len not subtract
# line 1441: stop -= 1 reached by index() when start > left; documented: return first index in range, should not decrement stop

import pytest
from sortedcontainers.sortedlist import SortedList












def test_index_value_not_in_range():
    """Index should raise ValueError when value exists but is outside the range.
    From docstring: 'Index must be between start and stop for the value to be considered present.'
    """
    sl = SortedList([1, 2, 2, 2, 3])
    # All 2s are at indices 1, 2, 3, but stop=2 excludes them
    with pytest.raises(ValueError):
        sl.index(2, start=0, stop=2)


























