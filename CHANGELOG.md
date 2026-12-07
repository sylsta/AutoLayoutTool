# CHANGELOG

The format is based on [Keep a Changelog](https://keepachangelog.com/), and this project adheres to [Semantic Versioning](https://semver.org/) since version 2.6.0 (versions before are numbered `X.Y`).

Before tagging a release, rename the `## Unreleased` section into `## X.Y.Z - YYYY-MM-DD`, then run `make changelog`: it copies this file, with the dates, into the `changelog` of `metadata.txt`. Inside a section, write `Added:`, `Changed:`, `Fixed:`… lines, not `###` headings.

<!-- the documentation (help/changelog.*.md) includes this file between the two markers -->
<!-- --8<-- [start:changelog] -->
## Unreleased

Added:

- Create a layout from the extent of layers chosen in a dialog (layer tree with groups, buffer in % on each side, remembered). Visible layers are pre-checked, except online services and tiles (basemaps); checked hidden layers frame the map without being shown
- New "QGIS default" page format, used by default (A4 was forced before)
- The default legend title and layout name follow the QGIS language ("Légende", "Mise en page automatique" in French…); custom texts are kept as typed
- Menu entry "AutoLayoutTool online help": opens the online documentation in the language of QGIS (English if not translated); also in the QGIS menu Help > Plugins
- `CITATION.cff` (citation metadata, DOI 10.13140/RG.2.2.25576.55047/1) and a "How to cite" section in the README and the documentation

Fixed:

- Margins could be smaller than requested on landscape pages: the map now fits in the page minus the margins
- The map could collapse to an empty frame ("invalid scale" in the scale bar)
- The settings window showed the saved settings instead of those applied with OK, and Cancel dropped the settings applied with OK during the session
- The translation was installed again at each reload of the plugin
- The legend is anchored by its corner on the map corner, whatever its final size
- An existing layout with the same name is no longer deleted when the margin is too large for the page
- The toolbar position is saved between sessions (Qt warning "QMainWindow::saveState(): 'objectName' not set")

Changed:

- Code reorganised as a Python package (`AutoLayoutTool/`: `core`, `gui`, `toolbelt`, `resources`), with unit tests; icons are read from files (no more compiled Qt resources)
- Greek translation files renamed from `gr` to `el`, the language code used by QGIS
- Licence declared as GPL-3.0-or-later everywhere (the source headers said GPL v2 or later; the `LICENSE` file was already the GPL v3)

## 2.5 - 2026-10-30

- Fix scale bar units

## 2.4 - 2026-10-30

- Major improvement and bug fixes

## 2.3 - 2026-03-22

- Metadata update for QGIS 4.x

## 2.2 - 2026-01-20

- Incrementing the print layout number in its title

## 2.1 - 2025-12-17

- Creates layout by rectangle drawing
- Bug fix concerning layout size calculation

## 2.0 - 2025-02-19

- Fix custom positioning issue (margin, north arrow, scale)
- Update translations

## 1.3 - 2025-02-17

- Implement Qt6 compatibility
- Bug fixes

## 1.2 - 2024-11-29

- Add config window for custom params
- Add visual help menu entry
- Still positioning bugs with custom locations

## 1.1 - 2021-11-30

- Fix positioning issue (margin, north arrow, scale)

## 1.0 - 2021-11-29

- Public release

## 0.3 - 2021-11-22

- Internationalization: add French language

## 0.2 - 2021-11-21

- Refactor class and file names

## 0.1 - 2021-11-20

- Initial release
<!-- --8<-- [end:changelog] -->
