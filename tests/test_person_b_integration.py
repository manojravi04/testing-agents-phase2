"""Regression checks for Person B's static-analysis integration."""
import importlib.machinery
import importlib.util
from pathlib import Path

from student.strategies.static_analysis import analyze_source
from student.strategies.selector import build_test_plan


def _load_extensionless_tool(name):
    path = Path(__file__).resolve().parents[1] / 'student' / 'tools' / name
    loader = importlib.machinery.SourceFileLoader(f'person_b_{name}', str(path))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


def test_methods_keep_owning_class_in_plan():
    source = '''class First:
    def __getitem__(self, key): return key
class Second:
    def __getitem__(self, key): return key + 1
'''
    functions = analyze_source(source)['functions']
    assert [(f['class_name'], f['function']) for f in functions] == [
        ('First', '__getitem__'), ('Second', '__getitem__')
    ]
    plan = build_test_plan({'valid_python': True, 'functions': functions})
    assert {p['class_name'] for p in plan} == {'First', 'Second'}


def test_mapping_suggestion_is_detected_but_not_asserted(tmp_path):
    sample = tmp_path / 'sample.py'
    sample.write_text('''class Cache:
    def __setitem__(self, key, value): pass
    def __getitem__(self, key): pass
class ReadOnly:
    def __getitem__(self, key): pass
''')
    tool = _load_extensionless_tool('metamorphic_testing')
    relationships = tool.inspect_file(sample)
    assert len(relationships) == 1
    match = relationships[0]
    assert match['class'] == 'Cache'
    assert match['relationship'] == 'mapping_set_get_consistency'
    assert match['requires_spec_validation'] is True
    assert match['operations'] == ['__setitem__', '__getitem__']


def test_spec_extractor_includes_mapping_methods(tmp_path):
    sample = tmp_path / 'sample.py'
    sample.write_text('''class Cache:
    def __setitem__(self, key, value): pass
    def __getitem__(self, key): pass
''')
    tool = _load_extensionless_tool('spec_extract')
    output = tool.inspect_file(sample)
    assert {method['name'] for method in output[0]['methods']} == {
        '__setitem__', '__getitem__'
    }
