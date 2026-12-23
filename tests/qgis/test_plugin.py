#! python3  # noqa: E265

"""Settings window and creation of a layout by the plugin (run in the QGIS Docker image of the CI)."""

import unittest

from qgis.testing import start_app

start_app()

# PyQGIS (after start_app)
from qgis.PyQt.QtTest import QTest  # noqa: E402

# project
from AutoLayoutTool.gui.dlg_config import AutoLayoutToolDialogConfig  # noqa: E402
from AutoLayoutTool.toolbelt import preferences  # noqa: E402


class TestConfigDialog(unittest.TestCase):
    def setUp(self):
        preferences.clear_custom()
        self.addCleanup(preferences.clear_custom)

    def test_save_available_while_typing(self):
        """Regression: Save stayed disabled until the field lost the focus."""
        for field in ("le_legend_title", "le_layout_name", "sb_margin_value"):
            with self.subTest(field=field):
                dialog = AutoLayoutToolDialogConfig()
                self.assertFalse(dialog.pb_save.isEnabled())
                widget = getattr(dialog, field)
                widget.selectAll()
                QTest.keyClicks(widget, "2")
                self.assertTrue(dialog.pb_save.isEnabled())
                dialog.write_custom_values()
                self.assertFalse(dialog.pb_save.isEnabled())
                QTest.keyClicks(widget, "5")  # margin: 25, below the maximum of 200
                self.assertTrue(dialog.pb_save.isEnabled())

    def test_filling_the_form_is_not_a_change(self):
        """Save is disabled when the window opens, even with saved values other than the defaults."""
        values = preferences.load()
        values["ITEMS_PLACEMENT"]["sb_margin_value_value"] = 15
        preferences.save(values)
        dialog = AutoLayoutToolDialogConfig()
        self.assertEqual(dialog.sb_margin_value.value(), 15)
        self.assertFalse(dialog.pb_save.isEnabled())


if __name__ == "__main__":
    unittest.main()
