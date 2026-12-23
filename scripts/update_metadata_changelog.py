#! python3  # noqa: E265

"""Write the changelog of metadata.txt from CHANGELOG.md, with the release dates.

qgis-plugin-ci can fill the changelog of metadata.txt itself, but only with
"Version X.Y.Z:" lines, without dates: it is disabled (changelog_include = false
in setup.cfg) and this script writes it instead, before a release:

    python scripts/update_metadata_changelog.py          # update metadata.txt
    python scripts/update_metadata_changelog.py --check  # fail if not up to date

The unit tests run the check: CI fails when CHANGELOG.md was changed without
updating metadata.txt, or when the version of metadata.txt is not the last one
of CHANGELOG.md. A development version (X.Y.dev, branch dev) is not in
CHANGELOG.md yet: only the changelog is checked.

The entry is written "changelog =", with a space: qgis-plugin-ci deletes the line "changelog="
when changelog_include is false, but not the lines below it. The whole text would then be read as
the end of the previous key, and the published version would have no changelog.
"""

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHANGELOG = ROOT / "CHANGELOG.md"
METADATA = ROOT / "AutoLayoutTool" / "metadata.txt"

# The changelog entry of metadata.txt, with or without a space before the equals sign
_CHANGELOG_KEY = re.compile(r"^changelog[ \t]*=", re.M)
# "## 2.6.0 - 2026-12-05" (as qgis-plugin-ci reads it); versions before 2.6.0 are numbered "X.Y"
_HEADING = re.compile(r"^## \[?(\d+\.\d+(?:\.\d+)?)\]?\s*-\s*(\d{4}-\d{2}-\d{2})\s*$")


def read_releases(changelog_text: str) -> list:
    """Return [(version, date, [lines])] of CHANGELOG.md, most recent first."""
    releases = []
    for line in changelog_text.splitlines():
        match = _HEADING.match(line)
        if match:
            releases.append((match.group(1), match.group(2), []))
        elif line.startswith("## "):
            releases.append(None)  # a section that is not a release: its lines are ignored
        elif releases and releases[-1] is not None and line.strip() and not line.startswith("<!--"):
            releases[-1][2].append(line.rstrip())
    return [release for release in releases if release is not None]


def _plain(line: str) -> str:
    """Text for metadata.txt: no Markdown code marks, no "%".

    QGIS and plugins.qgis.org read metadata.txt with configparser: a "%" would be
    taken as an interpolation and break the reading of the changelog.
    """
    return line.replace("`", "").replace("%", "")


def changelog_block(releases: list) -> str:
    """The "changelog =" entry of metadata.txt, continuation lines indented."""
    lines = ["changelog ="]  # the space matters: see the top of this file
    for version, date, text in releases:
        lines.append(f"    {version} ({date})")
        lines.extend(f"        {_plain(line)}" for line in text)
    return "\n".join(lines) + "\n"


def updated_metadata(metadata_text: str, releases: list) -> str:
    """metadata.txt with its changelog entry (the last entry of the file) replaced."""
    match = _CHANGELOG_KEY.search(metadata_text)
    if match is None:
        raise ValueError("no changelog entry in metadata.txt")
    head = metadata_text[: match.start()]
    # the entry ends at the next line that is neither indented nor empty
    rest = metadata_text[match.start() :].splitlines(keepends=True)
    tail_start = next(
        (i for i, line in enumerate(rest[1:], 1) if line.strip() and not line[0].isspace()),
        len(rest),
    )
    tail = "".join(rest[tail_start:])
    return head + changelog_block(releases) + (("\n" + tail) if tail else "")


def metadata_version(metadata_text: str) -> str:
    match = re.search(r"^version=(.*)$", metadata_text, re.M)
    return match.group(1).strip() if match else ""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="only check that metadata.txt is up to date")
    args = parser.parse_args()

    releases = read_releases(CHANGELOG.read_text(encoding="utf-8"))
    metadata = METADATA.read_text(encoding="utf-8")
    if not releases:
        print("No '## X.Y.Z - YYYY-MM-DD' section in CHANGELOG.md", file=sys.stderr)
        return 1
    version = metadata_version(metadata)
    if not version.endswith(".dev") and version != releases[0][0]:
        print(
            f"version={version} in metadata.txt, but the last release of CHANGELOG.md is {releases[0][0]}",
            file=sys.stderr,
        )
        return 1
    expected = updated_metadata(metadata, releases)
    if args.check:
        if expected != metadata:
            print("metadata.txt: changelog out of date, run scripts/update_metadata_changelog.py", file=sys.stderr)
            return 1
        return 0
    if expected != metadata:
        METADATA.write_text(expected, encoding="utf-8")
        print(f"{METADATA.relative_to(ROOT)}: changelog updated ({len(releases)} releases)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
