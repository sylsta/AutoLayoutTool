#! python3  # noqa: E265

"""No exec() nor eval() in the plugin.

plugins.qgis.org scans each uploaded zip with Bandit and blocks the version when
it finds exec() (B102, critical). This test fails before the upload instead.
"""

import ast
import unittest
from pathlib import Path

PLUGIN_DIR = Path(__file__).resolve().parents[2] / "AutoLayoutTool"
FORBIDDEN = {"exec", "eval"}


def forbidden_calls(source: str, filename: str = "<string>") -> list:
    """Return [(line, name)] of the calls to the built-in exec() or eval()."""
    calls = []
    for node in ast.walk(ast.parse(source, filename)):
        # dialog.exec() is an attribute, not the built-in: only bare names count
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN:
            calls.append((node.lineno, node.func.id))
    return calls


class TestNoExec(unittest.TestCase):
    def test_detection(self):
        self.assertEqual(forbidden_calls("exec(code, ns)\nx = eval('1')"), [(1, "exec"), (2, "eval")])
        self.assertEqual(forbidden_calls("dialog.exec()\napp.exec_()\nmsg.exec()"), [])

    def test_plugin_has_no_exec(self):
        found = []
        for path in sorted(PLUGIN_DIR.rglob("*.py")):
            source = path.read_text(encoding="utf-8")
            for line, name in forbidden_calls(source, str(path)):
                found.append(f"{path.relative_to(PLUGIN_DIR.parent)}:{line}: {name}()")
        self.assertEqual(found, [], "plugins.qgis.org blocks a plugin calling exec()")


if __name__ == "__main__":
    unittest.main()
