from pathlib import Path
import subprocess
import sys
import unittest


class ReadmeTraceTests(unittest.TestCase):
    def test_documented_handoff_matches_cli(self):
        root = Path(__file__).resolve().parents[1]
        readme = (root / "README.md").read_text(encoding="utf-8")
        block = readme.split("<!-- handoff-output-start -->\n", 1)[1]
        block = block.split("<!-- handoff-output-end -->", 1)[0]
        expected = "".join(line.removeprefix("    ") for line in block.splitlines(keepends=True))
        actual = subprocess.check_output(
            [sys.executable, "-m", "agent_workflows", "handoff"],
            cwd=root,
            text=True,
        )
        self.assertEqual(expected, actual)
