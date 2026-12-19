#! python3  # noqa: E265

"""CITATION.cff stays consistent with metadata.txt, CHANGELOG.md and LICENSE (no QGIS needed)."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def top_level_value(text, key):
    """Value of a top-level 'key: value' line of a YAML file (quotes removed)."""
    match = re.search(rf"^{re.escape(key)}:\s*(.+?)\s*$", text, re.M)
    return match.group(1).strip("\"'") if match else None


class TestCitation(unittest.TestCase):
    def setUp(self):
        self.cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
        metadata = (ROOT / "AutoLayoutTool" / "metadata.txt").read_text(encoding="utf-8")
        self.version = re.search(r"^version=(.+?)\s*$", metadata, re.M).group(1)
        if self.version.endswith(".dev"):
            # Branch dev: the version to cite is still the last released one
            changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
            self.version = re.search(r"^## (\S+) - \d{4}-\d{2}-\d{2}\s*$", changelog, re.M).group(1)

    def test_version_matches_metadata(self):
        self.assertEqual(
            top_level_value(self.cff, "version"),
            self.version,
            "update 'version' in CITATION.cff (version of metadata.txt)",
        )

    def test_date_matches_changelog(self):
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        match = re.search(rf"^## {re.escape(self.version)} - (\d{{4}}-\d{{2}}-\d{{2}})\s*$", changelog, re.M)
        self.assertIsNotNone(match, f"no '## {self.version} - YYYY-MM-DD' section in CHANGELOG.md")
        self.assertEqual(
            top_level_value(self.cff, "date-released"),
            match.group(1),
            "update 'date-released' in CITATION.cff (date of the version in CHANGELOG.md)",
        )

    def test_license_matches_license_file(self):
        self.assertEqual(top_level_value(self.cff, "license"), "GPL-3.0-or-later")
        self.assertIn("Version 3", (ROOT / "LICENSE").read_text(encoding="utf-8")[:300])


if __name__ == "__main__":
    unittest.main()
