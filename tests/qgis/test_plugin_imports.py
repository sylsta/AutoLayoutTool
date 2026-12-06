#! python3  # noqa: E265

"""Every module of the plugin imports in QGIS (run in the QGIS Docker image of the CI)."""

import importlib
import unittest

from qgis.testing import start_app

start_app()


class TestPluginImports(unittest.TestCase):
    def test_modules(self):
        for name in (
            "AutoLayoutTool",
            "AutoLayoutTool.plugin_main",
            "AutoLayoutTool.core.geometry",
            "AutoLayoutTool.core.layers",
            "AutoLayoutTool.core.layout_builder",
            "AutoLayoutTool.gui.dlg_config",
            "AutoLayoutTool.gui.dlg_layers",
            "AutoLayoutTool.gui.dlg_visual_help",
            "AutoLayoutTool.gui.rectangle_area_tool",
            "AutoLayoutTool.toolbelt.preferences",
            "AutoLayoutTool.toolbelt.qgis_compat",
        ):
            with self.subTest(module=name):
                importlib.import_module(name)

    def test_class_factory(self):
        from AutoLayoutTool import classFactory

        self.assertTrue(callable(classFactory))


if __name__ == "__main__":
    unittest.main()
