#! python3  # noqa: E265

"""Files the plugin loads at run time exist where the code looks for them (no QGIS needed)."""

import ast
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

PLUGIN_DIR = Path(__file__).resolve().parents[2] / "AutoLayoutTool"
RESOURCES = PLUGIN_DIR / "resources"
LANGUAGES = ("ar", "el", "es", "fr", "it", "pt", "ru", "zh")


class TestResources(unittest.TestCase):
    def test_icons(self):
        """Every icon named in plugin_main.py exists in resources/images/."""
        source = (PLUGIN_DIR / "plugin_main.py").read_text(encoding="utf-8")
        names = set(re.findall(r"""plugin_icon\(['"]([^'"]+)['"]\)""", source))
        names |= set(re.findall(r"""["']images["']\s*/\s*["']([^"']+)["']""", source))
        self.assertTrue(names)
        for name in sorted(names):
            with self.subTest(icon=name):
                self.assertTrue((RESOURCES / "images" / name).is_file())

    def test_default_settings_and_help(self):
        self.assertTrue((RESOURCES / "default.ini").is_file())
        self.assertTrue((RESOURCES / "help" / "AutoLayoutTool_visual_demo.gif").is_file())
        self.assertTrue((PLUGIN_DIR / "gui" / "dlg_config.ui").is_file())

    def test_translations(self):
        """One .ts and one .qm per language, named with the QGIS language code (el, not gr)."""
        for lang in LANGUAGES:
            with self.subTest(lang=lang):
                ts_file = RESOURCES / "i18n" / f"AutoLayoutTool_{lang}.ts"
                self.assertTrue(ts_file.is_file())
                self.assertTrue(ts_file.with_suffix(".qm").is_file())
                self.assertEqual(ET.parse(ts_file).getroot().get("language", "")[:2], lang)
        self.assertEqual(list((RESOURCES / "i18n").glob("*_gr.*")), [])

    def test_no_compiled_qt_resources(self):
        """Icons are read from files: no import of a compiled resources.py."""
        for path in PLUGIN_DIR.rglob("*.py"):
            tree = ast.parse(path.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, ast.ImportFrom):
                    names = [alias.name for alias in node.names]
                    with self.subTest(file=path.name):
                        self.assertNotIn("resources", names)
                        self.assertNotEqual(node.module, "resources")


if __name__ == "__main__":
    unittest.main()
