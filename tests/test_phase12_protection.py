"""Protect deterministic tests while allowing new LLM-created files."""
import subprocess
from student.agent import _restore_protected_tests

class LocalEnvironment:
    def __init__(self, cwd):
        self.cwd = cwd
    def execute(self, action):
        result = subprocess.run(action["command"], shell=True, cwd=self.cwd,
                                capture_output=True, text=True, timeout=120)
        return {"output": result.stdout + result.stderr, "returncode": result.returncode}

def test_restore_modified_test_and_keep_additional_file(tmp_path):
    output = tmp_path / 'tests_new'
    output.mkdir()
    name = 'test_agent_protected.py'
    original = 'def test_original():\n    assert 2 + 2 == 4\n'
    (output / name).write_text('def test_corrupted():\n    assert False\n')
    (output / 'test_agent_extra.py').write_text('def test_extra():\n    assert True\n')
    assert _restore_protected_tests(LocalEnvironment(tmp_path), output,
                                    {name: original}) == 1
    assert (output / name).read_text() == original
    assert (output / 'test_agent_extra.py').exists()

def test_restore_deleted_test(tmp_path):
    output = tmp_path / 'tests_new'
    name = 'test_agent_removed.py'
    original = 'def test_original():\n    assert True\n'
    assert _restore_protected_tests(LocalEnvironment(tmp_path), output,
                                    {name: original}) == 1
    assert (output / name).read_text() == original
