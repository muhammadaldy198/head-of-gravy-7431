import os
import subprocess
import sys
import tempfile
import unittest

from main import LINE, validate


class EntryTest(unittest.TestCase):
    def test_line_gate(self):
        self.assertEqual(validate(LINE), LINE)
        self.assertTrue(1 <= len(LINE) <= 140)
        self.assertNotIn("\n", LINE)

    def test_grader_style_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "nested", "entry.txt")
            env = dict(os.environ, ENTRY_OUTPUT=out)
            subprocess.run(
                [sys.executable, "-P", "-s",
                 os.path.join(os.path.dirname(__file__), "main.py")],
                cwd="/", env=env, check=True)
            with open(out, encoding="utf-8") as fh:
                self.assertEqual(fh.read(), LINE + "\n")


if __name__ == "__main__":
    unittest.main()
