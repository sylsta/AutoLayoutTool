#! python3  # noqa: E265

"""Check the metadata.txt inside a plugin zip, before it is released.

qgis-plugin-ci rewrites metadata.txt while it builds the zip: the file of the repository may be
right and the one of the zip wrong. Run by the CI jobs "package" (GitLab and GitHub):

    python scripts/check_package.py AutoLayoutTool.2.6.0.zip 2.6.0
"""

import argparse
import configparser
import sys
import zipfile
from pathlib import Path

METADATA = "AutoLayoutTool/metadata.txt"
# Keys that only hold True or False: any other text means that lines of another key were added to them
BOOLEAN_KEYS = ("experimental", "deprecated", "server")


def metadata_errors(metadata_text: str, version: str) -> list:
    """
    Problems found in metadata.txt
    :param metadata_text: str, content of metadata.txt
    :param version: str, version being released, e.g. '2.6.0'
    :return: list of str, empty if everything is right
    """
    parser = configparser.ConfigParser()  # default interpolation, as QGIS and plugins.qgis.org read it
    parser.read_string(metadata_text)
    general = dict(parser.items("general"))
    errors = []
    if general.get("version") != version:
        errors.append(f"version is {general.get('version')!r}, not {version!r}")
    changelog = general.get("changelog", "").strip()
    if not changelog:
        errors.append("changelog is missing or empty")
    elif not changelog.startswith(f"{version} ("):
        errors.append(f"changelog does not start with version {version}: {changelog.splitlines()[0]!r}")
    for key in BOOLEAN_KEYS:
        if key in general and general[key] not in ("True", "False"):
            errors.append(f"{key} should be True or False: {general[key][:60]!r}")
    return errors


def main(argv=None) -> int:
    """Check the zip given on the command line; return the exit code."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("archive", type=Path, help="plugin zip built by qgis-plugin-ci package")
    parser.add_argument("version", help="version being released (X.Y.Z)")
    args = parser.parse_args(argv)
    with zipfile.ZipFile(args.archive) as archive:
        errors = metadata_errors(archive.read(METADATA).decode("utf-8"), args.version)
    for error in errors:
        print(f"{args.archive}: {METADATA}: {error}", file=sys.stderr)
    if not errors:
        print(f"{args.archive}: {METADATA} is right")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
