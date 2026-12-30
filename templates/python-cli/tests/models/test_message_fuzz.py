# pylint: disable=missing-module-docstring,missing-class-docstring,missing-function-docstring
import importlib.util
import os
import subprocess
import sys
import unittest

from hypothesis import given, strategies as st

from {{project_id}}.models.message import Message

PROJECT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
FUZZ_TARGET = os.path.join(PROJECT_DIR, 'tests', 'fuzz', 'fuzz_message.py')
FUZZ_ARTIFACTS_DIR = os.path.join(PROJECT_DIR, 'stage', 'fuzz', '')

class TestMessageFuzz(unittest.TestCase):

    @given(st.text())
    def test_reverse_twice_returns_original_text(self, text):
        message = Message(text)
        message.reverse()
        message.reverse()
        self.assertEqual(message.get_text(), text)

    @given(st.text())
    def test_reverse_keeps_all_characters(self, text):
        message = Message(text)
        message.reverse()
        self.assertEqual(sorted(message.get_text()), sorted(text))

    @given(st.text())
    def test_upper_twice_equals_upper_once(self, text):
        message = Message(text)
        message.upper()
        upper_text = message.get_text()
        message.upper()
        self.assertEqual(message.get_text(), upper_text)

    @unittest.skipUnless(
        importlib.util.find_spec('atheris'), 'Atheris is only available on Linux x86_64'
    )
    def test_atheris_fuzz_target(self):
        os.makedirs(FUZZ_ARTIFACTS_DIR, exist_ok=True)
        result = subprocess.run(
            [sys.executable, FUZZ_TARGET, '-runs=10000', f'-artifact_prefix={FUZZ_ARTIFACTS_DIR}'],
            env={**os.environ, 'PYTHONPATH': PROJECT_DIR},
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
