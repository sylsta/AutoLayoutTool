#! python3  # noqa: E265

"""URL of the online documentation (no QGIS needed)."""

import re
import unittest
from pathlib import Path

from AutoLayoutTool.toolbelt.documentation import DOC_LANGUAGES, documentation_url

ROOT = Path(__file__).resolve().parents[2]
BASE = "https://autolayouttool.readthedocs.io/en/latest/"


class TestDocumentationUrl(unittest.TestCase):
    def test_translated_languages(self):
        self.assertEqual(documentation_url(BASE, "fr"), BASE + "fr/")
        self.assertEqual(documentation_url(BASE, "fr_FR"), BASE + "fr/")
        self.assertEqual(documentation_url(BASE, "pt_BR"), BASE + "pt/")
        self.assertEqual(documentation_url(BASE, "zh-Hans"), BASE + "zh/")

    def test_english_and_other_languages(self):
        for locale in ("en", "en_US", "de", "", None):
            self.assertEqual(documentation_url(BASE, locale), BASE)

    def test_trailing_slash_added(self):
        self.assertEqual(documentation_url(BASE.rstrip("/"), "it"), BASE + "it/")

    def test_languages_match_mkdocs(self):
        mkdocs = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
        locales = set(re.findall(r"^\s*- locale: (\w+)$", mkdocs, re.M))
        self.assertEqual(locales - {"en"}, set(DOC_LANGUAGES))


if __name__ == "__main__":
    unittest.main()
