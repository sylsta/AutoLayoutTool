#! python3  # noqa: E265

"""Check the plugin metadata (no QGIS needed).

Usage from the repo root folder:

    python -m pytest tests/unit
"""

import os
import re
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
        """Released version: 3 numbers (2.5 is the last one with 2 numbers); branch dev: X.Y.dev."""
        self.assertRegex(__about__.__version__, r"^(2\.5|\d+\.\d+\.\d+|\d+\.\d+\.dev)$")

    @unittest.skipUnless(os.environ.get("CI_COMMIT_TAG"), "only in the pipeline of a tag")
    def test_version_is_the_tag(self):
        """A tag is never released with another version, such as X.Y.dev, in metadata.txt."""
        tag = os.environ["CI_COMMIT_TAG"]
        if re.match(r"^\d+\.\d+\.\d+$", tag):
            self.assertEqual(__about__.__version__, tag)

    def test_qgis_versions(self):
        """The supported QGIS versions are 3.0 to 4.99."""
        general = __about__.__plugin_md__["general"]
        self.assertEqual(general["qgisminimumversion"], "3.00")
        self.assertEqual(general["qgismaximumversion"], "4.99")

    def test_urls(self):
        """Homepage: Read the Docs; repository and tracker: GitHub."""
        self.assertEqual(__about__.__uri_homepage__, "https://autolayouttool.readthedocs.io/")
        self.assertEqual(__about__.__uri_repository__, "https://github.com/sylsta/AutoLayoutTool")
        self.assertEqual(__about__.__uri_tracker__, "https://github.com/sylsta/AutoLayoutTool/issues")

    def test_no_comment(self):
        """metadata.txt only holds keys and values: explanations go to CONTRIBUTING.md or PUBLISHING.md."""
        for line in __about__.PLG_METADATA_FILE.read_text(encoding="utf-8").splitlines():
            self.assertFalse(line.lstrip().startswith(("#", ";")), line)


if __name__ == "__main__":
    unittest.main()
