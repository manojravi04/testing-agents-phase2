from operator import neg
from sortedcontainers import SortedKeyList

def test_count_value_not_in_list():
    """Test count when value is not in the list.
    
    Value exists in list but not with the given key.
    """
    skl = SortedKeyList([1, 2, 3], key=neg)
    assert skl.count(5) == 0
    assert skl.count(10) == 0

def test_count_exact_example_from_docstring():
    """Test the exact example from the docstring.
    
    skl = SortedKeyList([4, 4, 4, 4, 3, 3, 3, 2, 2, 1], key=neg)
    skl.count(2) should return 2.
    
    With key=neg:
    neg(4)=-4, neg(3)=-3, neg(2)=-2, neg(1)=-1
    Sorted order: -4, -4, -4, -4, -3, -3, -3, -2, -2, -1
    Value 2 has key -2, which appears twice (for the two 2's).
    """
    skl = SortedKeyList([4, 4, 4, 4, 3, 3, 3, 2, 2, 1], key=neg)
    assert skl.count(2) == 2
    assert skl.count(4) == 4
    assert skl.count(3) == 3
    assert skl.count(1) == 1

def test_count_single_element():
    """Test count on list with single element."""
    skl = SortedKeyList([5], key=neg)
    assert skl.count(5) == 1
    assert skl.count(1) == 0
    assert skl.count(10) == 0

def test_count_with_duplicates_and_key_function():
    """Test count with duplicate values and key function.
    
    Using modulo key to create duplicates.
    """

    def modulo(x):
        return x % 10
    skl = SortedKeyList([5, 15, 25, 30], key=modulo)
    assert skl.count(5) == 1
    assert skl.count(15) == 1
    assert skl.count(25) == 1
    assert skl.count(30) == 1

def test_count_after_adding_elements():
    """Test count after adding elements to the list.
    
    Tests state after operations.
    """
    skl = SortedKeyList([1, 2, 3], key=neg)
    assert skl.count(1) == 1
    skl.add(1)
    assert skl.count(1) == 2
    skl.add(1)
    assert skl.count(1) == 3
    skl.add(5)
    assert skl.count(5) == 1
