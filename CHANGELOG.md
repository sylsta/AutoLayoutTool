# CHANGELOG

The format is based on [Keep a Changelog](https://keepachangelog.com/), and this project adheres to [Semantic Versioning](https://semver.org/) since version 2.6.0 (versions before are numbered `X.Y`).

Before tagging a release, replace `Unreleased` by the date in the title of its section (`## X.Y.Z - Unreleased` becomes `## X.Y.Z - YYYY-MM-DD`), then run `make changelog`: it copies this file, with the dates, into the `changelog` of `metadata.txt`. Keep it short: one line for each change that users can see. Inside a section, write `Added:`, `Changed:`, `Fixed:`… lines, not `###` headings.

<!-- the documentation (help/changelog.*.md) includes this file between the two markers -->
<!-- --8<-- [start:changelog] -->
## 2.7.0 - Unreleased

Added:

- Round map scale (1:25 000 instead of 1:23 847), can be turned off in the settings
- Legend limited to what the map shows, can be turned off in the settings

Fixed:

- Texts cut in the settings window, depending on the language

## 2.6.0 - 2026-12-23

Added:

- Create a layout from the extent of chosen layers, with a buffer
- "QGIS default" page format, now the default one
- Default legend title and layout name in the language of QGIS
- Online documentation in 9 languages, opened from the plugin menu or Help > Plugins
- Citation metadata (`CITATION.cff`)

Fixed:

- Margins too small on landscape pages
- Map collapsed to an empty frame
- Map larger than the page with the screen page sizes (1920x1080, 1280x800, 1024x768)
- Legend not aligned with the corner of the map
- Existing layout deleted although the new one could not be created
- Message about the margin instead of "No loaded data" in an empty project
- Settings applied with OK lost when the settings window was opened again
- Save button of the settings window disabled while typing
- Toolbar position not saved between sessions

Changed:

- Greek translation now loaded by QGIS (`el` instead of `gr`)
- Licence declared as GPL-3.0-or-later everywhere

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
