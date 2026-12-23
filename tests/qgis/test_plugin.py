#! python3  # noqa: E265

"""Settings window and creation of a layout by the plugin (run in the QGIS Docker image of the CI)."""

import unittest
from unittest import mock

from qgis.testing import start_app

start_app()

# PyQGIS (after start_app)
from qgis.core import QgsCoordinateReferenceSystem, QgsProject, QgsRectangle  # noqa: E402
from qgis.PyQt.QtTest import QTest  # noqa: E402

# project
from AutoLayoutTool import plugin_main  # noqa: E402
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


class TestCreateLayout(unittest.TestCase):
    """The plugin with a fake QGIS interface: it only records the messages and the opened layouts."""

    def setUp(self):
        preferences.clear_custom()
        self.project = QgsProject.instance()
        self.project.clear()
        self.project.setCrs(QgsCoordinateReferenceSystem("EPSG:2154"))
        self.manager = self.project.layoutManager()
        self.iface = mock.MagicMock()
        self.plugin = plugin_main.AutoLayoutTool(self.iface)
        self.plugin.session_values = None  # set by initGui() in QGIS
        self.extent = QgsRectangle(700000, 6600000, 720000, 6608000)

    def names(self):
        """Names of the layouts of the project."""
        return [layout.name() for layout in self.manager.layouts()]

    def answer(self, button):
        """
        Answer the question about an existing layout without showing it
        :param button: int, 0 delete existing, 1 create another one, 2 cancel (order of creation)
        """
        buttons = [mock.sentinel.delete, mock.sentinel.create, mock.sentinel.cancel]
        message_box = mock.MagicMock()
        message_box.return_value.addButton.side_effect = buttons
        message_box.return_value.clickedButton.return_value = buttons[button]
        return mock.patch.object(plugin_main, "QMessageBox", message_box)

    def test_no_extent(self):
        """Regression: an empty project gave the message about a margin too large."""
        nan = float("nan")
        for extent in (QgsRectangle(), QgsRectangle(0, 0, 0, 0), QgsRectangle(nan, nan, nan, nan)):
            with self.subTest(extent=extent.toString()), mock.patch.object(self.plugin, "notify") as notify:
                self.plugin.draw_layout_from_extent(extent)
                self.assertEqual(notify.call_count, 1)
                self.assertEqual(notify.call_args[0][0], self.plugin.tr("No loaded data - aborting"))
                self.assertEqual(self.names(), [])

    def test_existing_layout(self):
        """Delete, create another one or cancel."""
        self.plugin.draw_layout_from_extent(self.extent)
        name = self.names()[0]
        self.manager.layouts()[0].setCustomProperty("test", "former")
        with self.answer(2):
            self.plugin.draw_layout_from_extent(self.extent)
        self.assertEqual(self.names(), [name])
        with self.answer(1):
            self.plugin.draw_layout_from_extent(self.extent)
        self.assertEqual(self.names(), [name, f"{name} (1)"])
        self.assertEqual(self.manager.layoutByName(name).customProperty("test"), "former")
        with self.answer(0):
            self.plugin.draw_layout_from_extent(self.extent)
        self.assertEqual(sorted(self.names()), [name, f"{name} (1)"])
        self.assertIsNone(self.manager.layoutByName(name).customProperty("test"))

    def test_existing_layout_kept_on_error(self):
        """Regression: the layout to replace was deleted before the new one was built."""
        self.plugin.draw_layout_from_extent(self.extent)
        name = self.names()[0]
        self.manager.layouts()[0].setCustomProperty("test", "former")
        failure = mock.patch.object(plugin_main.layout_builder, "add_legend", side_effect=RuntimeError("test"))
        with self.answer(0), failure:
            self.plugin.draw_layout_from_extent(self.extent)
        self.assertEqual(self.names(), [name])
        self.assertEqual(self.manager.layoutByName(name).customProperty("test"), "former")


if __name__ == "__main__":
    unittest.main()
