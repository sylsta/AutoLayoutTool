#! python3  # noqa: E265

"""Check the plugin metadata (no QGIS needed).

Usage from the repo root folder:

    python -m pytest tests/unit
"""

import unittest
from pathlib import Path

from AutoLayoutTool import __about__


class TestPluginMetadata(unittest.TestCase):
    """Test the content of metadata.txt, read through __about__."""

    def test_metadata_types(self):
        """Values have the expected types."""
        self.assertIsInstance(__about__.__author__, str)
        self.assertIsInstance(__about__.__email__, str)
        self.assertIsInstance(__about__.__keywords__, list)
        self.assertIsInstance(__about__.__summary__, str)
        self.assertIsInstance(__about__.__title__, str)
        self.assertIsInstance(__about__.__uri_homepage__, str)
        self.assertIsInstance(__about__.__uri_repository__, str)
        self.assertIsInstance(__about__.__uri_tracker__, str)
        self.assertIsInstance(__about__.__version__, str)
        self.assertIsInstance(__about__.__version_info__, tuple)

    def test_title(self):
        """The plugin name must not change: it identifies the plugin on plugins.qgis.org."""
        self.assertEqual(__about__.__title__, "AutoLayoutTool")

    def test_icon_exists(self):
        """The icon declared in metadata.txt exists."""
        self.assertTrue(Path(__about__.__icon_path__).is_file(), __about__.__icon_path__)

    def test_version_semver(self):
        """Version is made of 2 or 3 numbers."""
        self.assertIn(len(__about__.__version_info__), (2, 3))
        for part in __about__.__version_info__:
            self.assertIsInstance(part, int)

    def test_qgis_versions(self):
        """QGIS 3 and 4 compatibility is declared."""
        general = __about__.__plugin_md__["general"]
        self.assertTrue(general["qgisminimumversion"].startswith("3."))
        self.assertGreaterEqual(float(general["qgismaximumversion"]), 4.0)


if __name__ == "__main__":
    unittest.main()
