import json
import subprocess
import sys
import unittest
from pathlib import Path
from main import transform


class Tests(unittest.TestCase):
    def test_example(self):
        self.assertEqual(transform('diff --git a/x b/x\n--- a/x\n+++ b/x\n@@ -1 +1,2 @@\n-old\n+new\n+more\n'), {'x': {'added': 2, 'removed': 1}})

    def test_boundary(self):
        self.assertEqual(transform('+++ b/x'), {})

    def test_pipe(self):
        run = subprocess.run([sys.executable, "main.py"], input='diff --git a/x b/x\n--- a/x\n+++ b/x\n@@ -1 +1,2 @@\n-old\n+new\n+more\n',
                             text=True, capture_output=True, check=True)
        self.assertEqual(json.loads(run.stdout), {'x': {'added': 2, 'removed': 1}})

    def test_file(self):
        output = subprocess.check_output([sys.executable, "main.py", "example.txt"])
        self.assertEqual(json.loads(output), {'x': {'added': 2, 'removed': 1}})


if __name__ == "__main__":
    unittest.main()
