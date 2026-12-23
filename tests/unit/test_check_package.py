#! python3  # noqa: E265

"""metadata.txt of the release zip, once rewritten by qgis-plugin-ci (no QGIS needed)."""

import importlib.util
import re
import tempfile
import unittest
import zipfile
from pathlib import Path

from AutoLayoutTool import __about__

SCRIPT = Path(__file__).parents[2] / "scripts" / "check_package.py"
_spec = importlib.util.spec_from_file_location("check_package", SCRIPT)
script = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(script)


def packaged(metadata_text):
    """What qgis-plugin-ci does with changelog_include = false: it deletes the line "changelog=..."."""
    return re.sub(r"^changelog=.*$", "", metadata_text, flags=re.M)


class TestCheckPackage(unittest.TestCase):
    def setUp(self):
        metadata = __about__.PLG_METADATA_FILE.read_text(encoding="utf-8")
        # Only released versions are packaged. On the branch dev, the version (X.Y.dev) is not in the
        # changelog yet: test with the last released one.
        self.version = re.search(r"^changelog =\n\s+(\S+) \(", metadata, re.M).group(1)
        self.metadata = re.sub(r"^version=.*$", f"version={self.version}", metadata, flags=re.M)

    def test_repository_metadata_survives_packaging(self):
        """Regression: the changelog was lost and its text added to the key "server"."""
        self.assertEqual(script.metadata_errors(packaged(self.metadata), self.version), [])

    def test_damaged_metadata_is_refused(self):
        damaged = packaged(self.metadata.replace("\nchangelog =", "\nchangelog="))
        errors = " ".join(script.metadata_errors(damaged, self.version))
        self.assertIn("changelog is missing", errors)
        self.assertIn("server should be True or False", errors)

    def test_wrong_version(self):
        self.assertEqual(len(script.metadata_errors(self.metadata, "0.0.0")), 2)

    def test_zip(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "plugin.zip"
            with zipfile.ZipFile(archive, "w") as content:
                content.writestr(script.METADATA, self.metadata)
            self.assertEqual(script.main([str(archive), self.version]), 0)
            self.assertEqual(script.main([str(archive), "0.0.0"]), 1)


if __name__ == "__main__":
    unittest.main()
