#! python3  # noqa: E265

"""Plugin settings: default.ini, QgsSettings, migration of custom.ini (no QGIS needed).

QgsSettings is replaced by an in-memory fake with the same group/key behaviour.
"""

import importlib
import shutil
import sys
import tempfile
import types
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class FakeQgsSettings:
    """In-memory QgsSettings: keys are 'group/subgroup/key' strings."""

    store = {}

    def __init__(self):
        self.prefix = []

    def _key(self, key):
        return "/".join(self.prefix + [key]) if self.prefix else key

    def beginGroup(self, group):  # noqa: N802 (Qt API)
        self.prefix.append(group)

    def endGroup(self):  # noqa: N802 (Qt API)
        self.prefix.pop()

    def childGroups(self):  # noqa: N802 (Qt API)
        base = self._key("")
        return sorted(
            {k[len(base) :].split("/")[0] for k in self.store if k.startswith(base) and "/" in k[len(base) :]}
        )

    def childKeys(self):  # noqa: N802 (Qt API)
        base = self._key("")
        return [k[len(base) :] for k in self.store if k.startswith(base) and "/" not in k[len(base) :]]

    def value(self, key, default=None):
        return self.store.get(self._key(key), default)

    def setValue(self, key, value):  # noqa: N802 (Qt API)
        self.store[self._key(key)] = value

    def remove(self, key):
        for stored in [k for k in self.store if k == key or k.startswith(key + "/")]:
            del self.store[stored]

    def sync(self):
        pass


class FakeQCoreApplication:
    """Translations of a French QGIS."""

    translations = {"Legend": "Légende", "Automatic Layout": "Mise en page automatique"}

    @classmethod
    def translate(cls, context, text):
        return cls.translations.get(text, text) if context == "AutoLayoutTool" else text


class TestPreferences(unittest.TestCase):
    def setUp(self):
        FakeQgsSettings.store = {}
        fake_names = ("qgis", "qgis.core", "qgis.PyQt", "qgis.PyQt.QtCore")
        self._saved_modules = {name: sys.modules.get(name) for name in fake_names}
        qgis, qgis_core, qgis_pyqt, qgis_qtcore = (types.ModuleType(name) for name in fake_names)
        qgis_core.QgsSettings = FakeQgsSettings
        qgis_qtcore.QCoreApplication = FakeQCoreApplication
        qgis.core, qgis.PyQt, qgis_pyqt.QtCore = qgis_core, qgis_pyqt, qgis_qtcore
        sys.modules.update(dict(zip(fake_names, (qgis, qgis_core, qgis_pyqt, qgis_qtcore))))
        # a copy of the plugin, so that the legacy custom.ini can be created and removed safely
        self.tmp = Path(tempfile.mkdtemp())
        shutil.copytree(ROOT / "AutoLayoutTool", self.tmp / "AutoLayoutTool")
        sys.path.insert(0, str(self.tmp))
        for name in [n for n in sys.modules if n == "AutoLayoutTool" or n.startswith("AutoLayoutTool.")]:
            del sys.modules[name]
        self.prefs = importlib.import_module("AutoLayoutTool.toolbelt.preferences")
        self.legacy = self.tmp / "AutoLayoutTool" / "config" / "custom.ini"

    def tearDown(self):
        sys.path.remove(str(self.tmp))
        for name in [n for n in sys.modules if n == "AutoLayoutTool" or n.startswith("AutoLayoutTool.")]:
            del sys.modules[name]
        for name, module in self._saved_modules.items():
            if module is None:
                sys.modules.pop(name, None)
            else:
                sys.modules[name] = module
        shutil.rmtree(self.tmp)

    def test_defaults(self):
        values = self.prefs.load()
        self.assertFalse(self.prefs.has_custom())
        self.assertEqual(values["ITEMS_PLACEMENT"]["cbb_page_format_value"], "")  # QGIS default page size
        self.assertEqual(values["ITEMS_PLACEMENT"]["sb_margin_value_value"], "10")

    def test_save_load_clear(self):
        self.prefs.save({"ITEMS_PLACEMENT": {"sb_margin_value_value": 15}})
        self.assertTrue(self.prefs.has_custom())
        self.assertEqual(self.prefs.load()["ITEMS_PLACEMENT"]["sb_margin_value_value"], "15")
        self.assertEqual(self.prefs.load(use_custom=False)["ITEMS_PLACEMENT"]["sb_margin_value_value"], "10")
        self.prefs.clear_custom()
        self.assertFalse(self.prefs.has_custom())

    def test_legacy_ini_migration(self):
        self.legacy.parent.mkdir(exist_ok=True)
        self.legacy.write_text(
            "[ITEMS_PLACEMENT]\ncbb_north_value = 3\ncbb_page_format_value = A3\n"
            "[UI_OPTIONS]\ncb_show_help_icon = False\n",
            encoding="utf-8",
        )
        values = self.prefs.load()
        self.assertEqual(values["ITEMS_PLACEMENT"]["cbb_north_value"], "3")
        self.assertEqual(values["ITEMS_PLACEMENT"]["cbb_page_format_value"], "A3")
        self.assertFalse(self.prefs.to_bool(values["UI_OPTIONS"]["cb_show_help_icon"]))
        self.assertFalse(self.legacy.exists())
        # not imported again after "restore defaults", even if the file could not be deleted
        self.prefs.clear_custom()
        self.legacy.write_text("[ITEMS_PLACEMENT]\ncbb_north_value = 3\n", encoding="utf-8")
        self.prefs.load()
        self.assertFalse(self.prefs.has_custom())

    def test_default_texts_follow_qgis_language(self):
        items = self.prefs.load()["ITEMS_PLACEMENT"]
        self.assertEqual(items["le_legend_title_value"], "Légende")
        self.assertEqual(items["le_layout_name_value"], "Mise en page automatique")
        # saving the dialog unchanged stores the English texts: they still follow the language
        self.prefs.save({"ITEMS_PLACEMENT": dict(items, sb_margin_value_value=15)})
        self.assertEqual(FakeQgsSettings.store["AutoLayoutTool/ITEMS_PLACEMENT/le_legend_title_value"], "Legend")
        self.assertEqual(
            FakeQgsSettings.store["AutoLayoutTool/ITEMS_PLACEMENT/le_layout_name_value"], "Automatic Layout"
        )
        self.assertEqual(self.prefs.load()["ITEMS_PLACEMENT"]["le_legend_title_value"], "Légende")
        self.assertEqual(
            self.prefs.load(use_custom=False)["ITEMS_PLACEMENT"]["le_layout_name_value"], "Mise en page automatique"
        )

    def test_custom_texts_are_kept(self):
        self.prefs.save(
            {"ITEMS_PLACEMENT": {"le_legend_title_value": "Occupation du sol", "le_layout_name_value": "Carte"}}
        )
        items = self.prefs.load()["ITEMS_PLACEMENT"]
        self.assertEqual(items["le_legend_title_value"], "Occupation du sol")
        self.assertEqual(items["le_layout_name_value"], "Carte")

    def test_same_values(self):
        saved = {
            "ITEMS_PLACEMENT": {"sb_margin_value_value": "10", "cbb_north_value": "0"},
            "UI_OPTIONS": {"cb_show_help_icon": "true"},
        }
        form = {
            "ITEMS_PLACEMENT": {"sb_margin_value_value": 10, "cbb_north_value": 0},
            "UI_OPTIONS": {"cb_show_help_icon": True},
        }
        self.assertTrue(self.prefs.same_values(form, saved))
        form["ITEMS_PLACEMENT"]["sb_margin_value_value"] = 20
        self.assertFalse(self.prefs.same_values(form, saved))
        form["ITEMS_PLACEMENT"]["sb_margin_value_value"] = 10
        form["UI_OPTIONS"]["cb_show_help_icon"] = False
        self.assertFalse(self.prefs.same_values(form, saved))

    def test_to_bool(self):
        for value in (True, "true", "True", "1", "yes", "on"):
            self.assertTrue(self.prefs.to_bool(value))
        for value in (False, "false", "False", "0", "no", "off"):
            self.assertFalse(self.prefs.to_bool(value))
        self.assertTrue(self.prefs.to_bool(None, default=True))


if __name__ == "__main__":
    unittest.main()
