import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class EntryTests(unittest.TestCase):
    def test_program_writes_one_valid_deterministic_line(self):
        with tempfile.TemporaryDirectory() as folder:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=folder)
            command = [sys.executable, str(Path(__file__).with_name('main.py'))]
            first = subprocess.run(command, env=env, capture_output=True)
            self.assertEqual(first.returncode, 0, first.stderr.decode())
            target = Path(folder, 'entry.txt')
            data = target.read_bytes()
            text = data.decode('utf-8')
            self.assertTrue(1 <= len(text) <= 200)
            self.assertEqual(text, text.strip())
            self.assertNotIn('\n', text)
            self.assertNotIn('\r', text)
            self.assertTrue(text.startswith('Please select all squares'))
            self.assertEqual(sorted(p.name for p in Path(folder).iterdir()), ['entry.txt'])
            second = subprocess.run(command, env=env, capture_output=True)
            self.assertEqual(second.returncode, 0, second.stderr.decode())
            self.assertEqual(target.read_bytes(), data)


if __name__ == '__main__':
    unittest.main()
