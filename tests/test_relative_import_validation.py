from student.strategies.validation import validate_test_source


def test_rejects_relative_import():
    source = """
from .context import sortedcontainers

def test_example():
    assert True
"""
    valid, problems = validate_test_source(source)
    assert not valid
    assert any("Relative imports" in p for p in problems)


def test_accepts_absolute_import():
    source = """
from sortedcontainers import SortedList

def test_example():
    assert list(SortedList([3, 1, 2])) == [1, 2, 3]
"""
    valid, problems = validate_test_source(source)
    assert valid, problems
