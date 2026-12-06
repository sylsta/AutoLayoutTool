#! python3  # noqa: E265

"""
Metadata about the package to easily retrieve information about it.

Everything is read from metadata.txt, which stays the single source of truth.
This module must stay importable without QGIS (it is used by unit tests).
"""

# standard library
from configparser import ConfigParser
from datetime import date
from pathlib import Path

__all__ = [
    "__author__",
    "__copyright__",
    "__email__",
    "__icon_path__",
    "__keywords__",
    "__license__",
    "__summary__",
    "__title__",
    "__title_clean__",
    "__uri_documentation__",
    "__uri_homepage__",
    "__uri_repository__",
    "__uri_tracker__",
    "__version__",
    "__version_info__",
    "DIR_PLUGIN_ROOT",
    "PLG_METADATA_FILE",
]

DIR_PLUGIN_ROOT: Path = Path(__file__).parent
PLG_METADATA_FILE: Path = DIR_PLUGIN_ROOT.resolve() / "metadata.txt"


def plugin_metadata_as_dict() -> dict:
    """Read plugin metadata.txt and return it as a dict of dicts.

    :raises FileNotFoundError: if metadata.txt is not found
    :return: metadata, by section
    :rtype: dict
    """
    config = ConfigParser(interpolation=None)
    if PLG_METADATA_FILE.is_file():
        config.read(PLG_METADATA_FILE.resolve(), encoding="UTF-8")
        return {s: dict(config.items(s)) for s in config.sections()}
    raise FileNotFoundError(f"Plugin metadata.txt not found at: {PLG_METADATA_FILE.resolve()}")


__plugin_md__: dict = plugin_metadata_as_dict()

__author__: str = __plugin_md__.get("general").get("author")
__copyright__: str = f"2021 - {date.today().year}, {__author__}"
__email__: str = __plugin_md__.get("general").get("email")
__icon_path__: Path = DIR_PLUGIN_ROOT.resolve() / __plugin_md__.get("general").get("icon")
__keywords__: list = [t.strip() for t in __plugin_md__.get("general").get("tags").split(",") if t.strip()]
__license__: str = "GPL-3.0-or-later"
__summary__: str = __plugin_md__.get("general").get("description")

__title__: str = __plugin_md__.get("general").get("name")
__title_clean__: str = "".join(e for e in __title__ if e.isalnum())

__uri_homepage__: str = __plugin_md__.get("general").get("homepage")
__uri_repository__: str = __plugin_md__.get("general").get("repository")
__uri_tracker__: str = __plugin_md__.get("general").get("tracker")

__version__: str = __plugin_md__.get("general").get("version")
__version_info__: tuple = tuple(
    int(num) if num.isdigit() else num for num in __version__.replace("-", ".", 1).split(".")
)

# URL of the online documentation (Read the Docs, built from help/ with MkDocs)
# English documentation; the other languages are in sub-folders (toolbelt/documentation.py)
__uri_documentation__: str = "https://autolayouttool.readthedocs.io/en/latest/"

if __name__ == "__main__":
    print(f"{__title__} {__version__} — {__summary__}")
