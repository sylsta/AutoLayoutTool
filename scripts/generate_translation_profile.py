#! python3  # noqa: E265

"""Generate the Qt translation project file (plugin_translation.pro).

The .pro file lists the Python sources and Qt Designer forms to scan, and the
.ts files to update. Then run, from AutoLayoutTool/resources/i18n/:

    pylupdate5 -noobsolete -verbose plugin_translation.pro    # update .ts files
    lrelease AutoLayoutTool_*.ts                               # compile .qm files

or simply ``make i18n-update`` and ``make i18n-compile`` from the repo root.
"""

from pathlib import Path

DIR_ROOT = Path(__file__).resolve().parents[1]
DIR_PLUGIN = DIR_ROOT / "AutoLayoutTool"
DIR_I18N = DIR_PLUGIN / "resources" / "i18n"
PREFIX = "AutoLayoutTool"
LANGUAGES = ("ar", "el", "es", "fr", "it", "pt", "ru", "zh")


def _relative(path: Path) -> str:
    """Path relative to the i18n folder, with forward slashes."""
    return Path("../..", path.relative_to(DIR_PLUGIN)).as_posix()


def generate() -> Path:
    """Write plugin_translation.pro and return its path."""
    sources = sorted(
        p
        for p in DIR_PLUGIN.rglob("*.py")
        if p.name not in ("__init__.py", "__about__.py")
    )
    forms = sorted(DIR_PLUGIN.rglob("*.ui"))

    lines = [
        "FORMS = " + " \\\n    ".join(_relative(p) for p in forms),
        "",
        "SOURCES = " + " \\\n    ".join(_relative(p) for p in sources),
        "",
        "TRANSLATIONS = " + " \\\n    ".join(f"{PREFIX}_{lang}.ts" for lang in LANGUAGES),
        "",
    ]
    pro_file = DIR_I18N / "plugin_translation.pro"
    pro_file.write_text("\n".join(lines), encoding="utf-8")
    return pro_file


if __name__ == "__main__":
    print(f"Generated: {generate()}")
